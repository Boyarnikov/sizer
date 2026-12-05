import os
from pathlib import Path
from warnings import deprecated

from typing import Union

OTHER = "прочие"

CATEGORIES: dict[str, dict] = {
    "изображения": {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp"},
    "видео": {".mp4", ".mkv", ".avi", ".mov", ".webm"},
    "аудио": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "документы": {".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".md"},
    "архивы": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "код": {".py", ".js", ".ts", ".html", ".css", ".ipynb"},
    OTHER: {},
}


def file_category(filename) -> str:
    suffix = "." + filename.split(".")[-1]
    for name, extensions in CATEGORIES.items():
        if suffix in extensions:
            return name
    return OTHER


class Record:
    path: str
    size: int

    def __init__(self, path, size):
        self.path = path
        self.size = size


class ScanTreeResult:
    bytes: int                          # total counted size of all files
    files: int                          # total amount of found files
    folders: int                        # total amount of found subfolders
    subdirs: set[Record]                # all found dir paths with depth=0 size
    filesizes: set[Record]              # all found files with their sizes
    categories: dict[str, set[Record]]  # all found file categories with their sizes

    def __init__(self):
        self.bytes = 0
        self.files = 0
        self.folders = 0
        self.subdirs = set()
        self.filesizes = set()
        self.categories = {name: set() for name in CATEGORIES.keys()}



def scan_tree(root: Union[Path, str], depth: int = -1, include_hidden: bool = True) -> ScanTreeResult:
    """
    Search given root path and collect statistics in return
    :param root: path to root dir or string representation
    :param depth: depth of search. inf if depth=-1, default=-1
    """
    if type(root) is str:
        root = Path(root)
        if not root.is_dir():
            raise ValueError("Not a path to a folder")

    result = ScanTreeResult()

    for dirpath, dirnames, filenames in os.walk(root):
        fullpath = Path(dirpath)
        relative_path = fullpath.relative_to(root)
        if len(fullpath.relative_to(root).parts) > depth and depth != -1:
            continue
        if not include_hidden:
            dirnames[:] = [d for d in dirnames if not d.startswith(".")]
            if relative_path.name.startswith("."):
                continue

        dir_record = Record(fullpath, 0)
        result.subdirs.add(dir_record)
        result.folders += 1

        if not include_hidden:
            filenames[:] = [f for f in filenames if not f.startswith(".")]
        result.files += len(filenames)

        for filename in filenames:
            filepath = Path(dirpath) / filename
            filesize = filepath.stat().st_size
            file_record = Record(filepath, filesize)

            result.filesizes.add(file_record)

            category = file_category(filename)
            result.categories[category].add(file_record)

            result.bytes += filesize
            dir_record.size += filesize

    return result
