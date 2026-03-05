from pathlib import Path
from langchain_core.tools import tool

SANDBOX_DIR = Path("sandbox").resolve()
SANDBOX_DIR.mkdir(exist_ok=True)


def _safe_path(path: str) -> Path:
    newPath = SANDBOX_DIR.joinpath(path).resolve()
    if not newPath.is_relative_to(SANDBOX_DIR):
        raise PermissionError(f"Access denied: '{path}' is outside the sandbox")
    return newPath


@tool
def list_files() -> list[str]:
    """
    Returns a list of all files.
    """
    return [f.name for f in SANDBOX_DIR.iterdir()]


@tool
def read_file(path: str) -> str:
    """
    Returns the contents of a file with the path.
    """
    try:
        with open(_safe_path(path), "r") as f:
            content = f.read()
    except FileNotFoundError:
        return f"Error: file '{path}' does not exist"

    return content


@tool
def write_file(path: str, content: str) -> str:
    """
    Writes the given content into a file with the path. If the file exists it will be overwritten, if it doesn't exist a new file will be created.
    """
    with open(_safe_path(path), "w") as f:
        f.write(content)

    return "File written successfully"


__all__ = ["list_files", "read_file", "write_file"]
