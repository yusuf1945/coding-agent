from pathlib import Path

BASE_DIR = Path(__file__).parent
TEMP_REPOS_DIR = BASE_DIR / "temp_repos"

IGNORED_DIRS = {
    ".git",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".idea",
    ".vscode",
    "venv",
    ".venv",
    "env",
    "node_modules",
    "dist",
    "build",
}

ALLOWED_EXTENSIONS = {
    ".py",
    ".js",
    ".ts",
    ".java",
    ".md",
    ".txt",
    ".json",
    ".yaml",
    ".yml",
    ".toml",
    ".ini",
    ".html",
    ".css",
}

MAX_FILE_SIZE_BYTES = 300_000