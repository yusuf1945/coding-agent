from pathlib import Path
from config import IGNORED_DIRS, ALLOWED_EXTENSIONS


def should_ignore_path(path: Path) -> bool:

    return any(part in IGNORED_DIRS for part in path.parts)


def is_allowed_file(path: Path) -> bool:

    return path.is_file() and path.suffix.lower() in ALLOWED_EXTENSIONS


def list_repo_files(repo_path: Path) -> list[Path]:

    repo_path = Path(repo_path)
    files = []

    for path in repo_path.rglob("*"):
        if should_ignore_path(path):
            continue

        if is_allowed_file(path):
            files.append(path)

    return sorted(files)


def get_relative_paths(repo_path: Path) -> list[str]:

    repo_path = Path(repo_path)
    files = list_repo_files(repo_path)

    return [str(file.relative_to(repo_path)) for file in files]


def build_tree_text(repo_path: Path, max_files: int = 300) -> str:
    """
    Creating Simple readable file tree structure for the repo.
    """
    repo_path = Path(repo_path)
    relative_paths = get_relative_paths(repo_path)

    lines = [f"📁 {repo_path.name}/"]

    for rel_path in relative_paths[:max_files]:
        depth = rel_path.count("\\") + rel_path.count("/")
        indent = "  " * depth
        file_name = Path(rel_path).name
        lines.append(f"{indent}📄 {file_name}")

    if len(relative_paths) > max_files:
        lines.append(f"... and {len(relative_paths) - max_files} more files")

    return "\n".join(lines)


def get_repo_stats(repo_path: Path) -> dict:
    """
    Basic repo statistics.
    """
    files = list_repo_files(repo_path)

    extension_count = {}

    for file in files:
        ext = file.suffix.lower()
        extension_count[ext] = extension_count.get(ext, 0) + 1

    return {
        "total_files": len(files),
        "extension_count": extension_count,
    }