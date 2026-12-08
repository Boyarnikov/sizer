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
