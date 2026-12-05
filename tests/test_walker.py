import pytest
from sizer.walker import scan_tree


@pytest.fixture
def make_tree(tmp_path):
    def _make_tree(files):
        root = tmp_path / "disk"
        for relpath, size in files.items():
            path = root / relpath
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"x" * size)
        return root
    return _make_tree


def test_totals_for_files_and_folders(make_tree):
    # Given
    files = {
        r"a.png": 100,
        r"folder1\b.mp3": 20_000,
        r"folder1\c.mp4": 4_000_000
    }
    root = make_tree(files)
    # When
    result = scan_tree(root)
    # Then
    assert result.folders == 2
    assert result.files == 3
    assert result.bytes == 4_020_100



def test_totals_for_files_and_folders_many_subfolders(make_tree):
    # Given

    files = {
        r"a.png": 100,
        r"folder1\b.mp3": 20_000,
        r"folder1\a\c.mp4": 4_000_000,
        r"folder1\a\b\c.mp4": 4_000_000,
        r"folder1\a\b\c\c.mp4": 4_000_000,
        r"folder1\a\b\c\d\c.mp4": 4_000_000
    }
    root = make_tree(files)

    # When
    result = scan_tree(root)
    # Then
    assert result.folders == 6
    assert result.files == 6
    assert result.bytes == 16_020_100


def test_depth(make_tree):
    # Given

    files = {
        r"a.png": 100,
        r"folder1\b.mp3": 20_000,
        r"folder1\a\c.mp4": 4_000_000,
        r"folder1\a\b\c.mp4": 4_000_000,
        r"folder1\a\b\c\c.mp4": 4_000_000,
        r"folder1\a\b\c\d\c.mp4": 4_000_000
    }
    root = make_tree(files)

    # When
    result = scan_tree(root, depth=1)
    # Then
    assert result.folders == 2
    assert result.files == 2
    assert result.bytes == 20_100



def test_hidden(make_tree):
    # Given

    files = {
        r"a.png": 100,
        r".a.png": 200,
        r".venv\b.mp3": 20_000,
        r".venv\Liv\b.mp3": 200_000,
        r"hello\.venv\Lib\b.mp3": 2_000_000,
    }
    root = make_tree(files)

    # When
    result = scan_tree(root, depth=1, include_hidden=False)
    # Then
    assert result.folders == 2
    assert result.files == 1
    assert result.bytes == 100