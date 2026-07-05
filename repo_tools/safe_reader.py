from pathlib import Path
from config import MAX_FILE_SIZE_BYTES


def is_path_inside_repo(repo_path: Path, file_path: Path) -> bool:
    """
    Ensure karta hai ki file repo ke andar hi ho.
    Koi user '../secret.txt' jaisa path na read karwa de.
    """
    repo_path = repo_path.resolve()
    file_path = file_path.resolve()

    return str(file_path).startswith(str(repo_path))


def read_file_safely(repo_path: Path, relative_file_path: str) -> str:
    """
    Repo ke andar ki file safely read karta hai.
    """
    repo_path = Path(repo_path)
    file_path = repo_path / relative_file_path

    if not is_path_inside_repo(repo_path, file_path):
        raise ValueError("Unsafe file path. File is outside repo.")

    if not file_path.exists():
        raise FileNotFoundError("File does not exist.")

    if not file_path.is_file():
        raise ValueError("Selected path is not a file.")

    file_size = file_path.stat().st_size

    if file_size > MAX_FILE_SIZE_BYTES:
        raise ValueError(
            f"File too large to read safely: {file_size} bytes"
        )

    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return file_path.read_text(encoding="latin-1")


def read_file_with_line_numbers(repo_path: Path, relative_file_path: str) -> str:
    """
    File content ke saath line numbers add karta hai.
    """
    content = read_file_safely(repo_path, relative_file_path)
    lines = content.splitlines()

    numbered_lines = []

    for index, line in enumerate(lines, start=1):
        numbered_lines.append(f"{index:4} | {line}")

    return "\n".join(numbered_lines)