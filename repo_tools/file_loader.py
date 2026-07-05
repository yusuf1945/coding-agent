import shutil
import zipfile
from pathlib import Path
from config import TEMP_REPOS_DIR


def clear_temp_repos() -> None:
    """
    temp_repos folder ko clean karta hai.
    Har new upload ke liye fresh workspace chahiye.
    """
    TEMP_REPOS_DIR.mkdir(exist_ok=True)

    for item in TEMP_REPOS_DIR.iterdir():
        if item.is_dir():
            shutil.rmtree(item)
        else:
            item.unlink()


def is_safe_zip_path(base_dir: Path, target_path: Path) -> bool:
    """
    Zip slip attack se bachne ke liye.
    Koi zip file '../../evil.py' jaisa path dekar bahar extract na ho jaye.
    """
    try:
        base_dir = base_dir.resolve()
        target_path = target_path.resolve()
        return str(target_path).startswith(str(base_dir))
    except Exception:
        return False


def extract_zip_safely(uploaded_file) -> Path:
    """
    Uploaded ZIP ko temp_repos me safely extract karta hai.
    Return: extracted repo ka path.
    """
    clear_temp_repos()

    zip_path = TEMP_REPOS_DIR / "uploaded_repo.zip"

    with open(zip_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    extract_dir = TEMP_REPOS_DIR / "repo"
    extract_dir.mkdir(exist_ok=True)

    with zipfile.ZipFile(zip_path, "r") as zip_ref:
        for member in zip_ref.infolist():
            target_path = extract_dir / member.filename

            if not is_safe_zip_path(extract_dir, target_path):
                raise ValueError(f"Unsafe path detected in zip: {member.filename}")

            zip_ref.extract(member, extract_dir)

    zip_path.unlink()

    return find_actual_repo_root(extract_dir)


def find_actual_repo_root(extract_dir: Path) -> Path:
    """
    Kabhi zip ke andar ek extra folder hota hai:
    repo.zip -> my-project -> files

    Ye function actual repo root find karta hai.
    """
    items = list(extract_dir.iterdir())

    if len(items) == 1 and items[0].is_dir():
        return items[0]

    return extract_dir