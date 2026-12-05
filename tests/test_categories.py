import pytest
from sizer.walker import file_category, OTHER


def test_file_type():
    # Given
    filename = "hello_world.py"
    # When
    category = file_category(filename)
    # Then
    assert category == "код"


def test_file_other():
    # Given
    filename = "hello_world.noname"
    # When
    category = file_category(filename)
    # Then
    assert category == OTHER


def test_file_no_dot():
    # Given
    filename = "hello_world"
    # When
    category = file_category(filename)
    # Then
    assert category == OTHER