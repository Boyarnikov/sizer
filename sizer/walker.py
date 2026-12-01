import os
from pathlib import Path
from warnings import deprecated


def scan_tree(root: Path, depth: int = -1, include_hidden: bool = True) -> dict:
    """
    Search given root path and collect statistics in return
    :param root: path to root dir
    :param depth: depth of search. inf if depth=-1, default=-1
    """

    result = {
        "bytes": 0,  # total counted size of all files
        "files": 0,  # total amount of found files
        "folders": 0,  # total amount of found subfolders
        "subdirs": {},  # all found dir paths with depth=0 size
        "filesizes": {}  # all found files with their sizes
    }

    # ToDo: Fix when subfolder is not ignored when inside ignored folder like /folder/.venv/path
    for dirpath, dirnames, filenames in os.walk(root):
        fullpath = Path(dirpath)
        relative_path = fullpath.relative_to(root)
        if len(fullpath.relative_to(root).parts) > depth and depth != -1:
            continue
        if not include_hidden and relative_path.name.startswith("."):
            continue

        result['subdirs'][dirpath] = 0

        result['folders'] += 1
        result['files'] += len(filenames)

        for filename in filenames:
            if not include_hidden and filename.startswith("."):
                continue
            filepath = Path(dirpath) / filename
            filesize = filepath.stat().st_size
            result['filesizes'][filepath] = filesize
            result['bytes'] += filesize
            result['subdirs'][dirpath] += filesize

    return result


if __name__ == "__main__":
    print(scan_tree(Path(r"T:\PythonAI2026\IntroToIDE\Sizer\demo"), depth=-1, include_hidden=False))
