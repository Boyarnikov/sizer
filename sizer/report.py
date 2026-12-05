from sizer.walker import ScanTreeResult, Record

BYTE_UNITS = ("B", "KB", "MG", "GB", "TB")


def readable_size(size: int) -> str:
    sign = "-" if size < 0 else ""
    size = abs(size)
    unit = "B"
    for unit in BYTE_UNITS:
        if size // 1024 < 1:
            break
        elif unit != BYTE_UNITS[-1]:
            size //= 1024
    return f"{sign}{size}{unit}"


def render_scan(result: ScanTreeResult) -> str:
    report = ""
    report += f"Просканирована папка\n"
    report += f"Обнаружены {result.folders} папок\n"
    report += f"Обнаружены {result.files} файлов\n"

    report += f"Разбиение по категориям:\n"

    for category in result.categories:
        files = result.categories[category]
        filesizes = sum([file.size for file in files])
        report += f"\t{category}: {readable_size(filesizes)} \n"

    return report
