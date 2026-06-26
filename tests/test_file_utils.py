"""Tests for file_utils module."""

import json
import os
import pytest

from src.file_utils import (
    read_text_file,
    write_text_file,
    read_json_file,
    write_json_file,
    read_csv_file,
    write_csv_file,
    file_hash,
    list_files,
    get_file_info,
    merge_files,
)


@pytest.fixture
def tmp_dir(tmp_path):
    return tmp_path


class TestReadTextFile:
    def test_read_existing_file(self, tmp_dir):
        filepath = tmp_dir / "test.txt"
        filepath.write_text("hello world", encoding="utf-8")
        assert read_text_file(str(filepath)) == "hello world"

    def test_read_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            read_text_file("/nonexistent/file.txt")

    def test_read_directory_raises(self, tmp_dir):
        with pytest.raises(ValueError, match="Not a file"):
            read_text_file(str(tmp_dir))


class TestWriteTextFile:
    def test_write_file(self, tmp_dir):
        filepath = tmp_dir / "output.txt"
        write_text_file(str(filepath), "test content")
        assert filepath.read_text(encoding="utf-8") == "test content"

    def test_write_creates_directories(self, tmp_dir):
        filepath = tmp_dir / "sub" / "dir" / "output.txt"
        write_text_file(str(filepath), "nested content")
        assert filepath.read_text(encoding="utf-8") == "nested content"

    def test_write_non_string_raises(self, tmp_dir):
        with pytest.raises(TypeError, match="string"):
            write_text_file(str(tmp_dir / "out.txt"), 123)


class TestReadJsonFile:
    def test_read_valid_json(self, tmp_dir):
        filepath = tmp_dir / "data.json"
        filepath.write_text('{"key": "value"}', encoding="utf-8")
        result = read_json_file(str(filepath))
        assert result == {"key": "value"}

    def test_read_invalid_json(self, tmp_dir):
        filepath = tmp_dir / "bad.json"
        filepath.write_text("{invalid json}", encoding="utf-8")
        with pytest.raises(ValueError, match="Invalid JSON"):
            read_json_file(str(filepath))

    def test_read_nonexistent_json(self):
        with pytest.raises(FileNotFoundError):
            read_json_file("/nonexistent.json")


class TestWriteJsonFile:
    def test_write_json(self, tmp_dir):
        filepath = tmp_dir / "output.json"
        data = {"name": "test", "values": [1, 2, 3]}
        write_json_file(str(filepath), data)
        with open(filepath, "r", encoding="utf-8") as f:
            loaded = json.load(f)
        assert loaded == data

    def test_write_json_creates_dirs(self, tmp_dir):
        filepath = tmp_dir / "sub" / "output.json"
        write_json_file(str(filepath), {"key": "val"})
        assert filepath.exists()


class TestReadCsvFile:
    def test_read_csv(self, tmp_dir):
        filepath = tmp_dir / "data.csv"
        filepath.write_text("name,age\nAlice,30\nBob,25\n", encoding="utf-8")
        result = read_csv_file(str(filepath))
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_read_nonexistent_csv(self):
        with pytest.raises(FileNotFoundError):
            read_csv_file("/nonexistent.csv")


class TestWriteCsvFile:
    def test_write_csv(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        data = [{"name": "Alice", "age": "30"}, {"name": "Bob", "age": "25"}]
        write_csv_file(str(filepath), data)
        result = read_csv_file(str(filepath))
        assert len(result) == 2
        assert result[0]["name"] == "Alice"

    def test_write_csv_custom_fieldnames(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        data = [{"name": "Alice", "age": "30"}]
        write_csv_file(str(filepath), data, fieldnames=["name", "age"])
        result = read_csv_file(str(filepath))
        assert result[0]["name"] == "Alice"

    def test_write_csv_empty_raises(self, tmp_dir):
        filepath = tmp_dir / "output.csv"
        with pytest.raises(ValueError, match="empty"):
            write_csv_file(str(filepath), [])


class TestFileHash:
    def test_hash_file(self, tmp_dir):
        filepath = tmp_dir / "hash_test.txt"
        filepath.write_text("hello", encoding="utf-8")
        h = file_hash(str(filepath))
        assert isinstance(h, str)
        assert len(h) == 64  # sha256

    def test_hash_md5(self, tmp_dir):
        filepath = tmp_dir / "hash_test.txt"
        filepath.write_text("hello", encoding="utf-8")
        h = file_hash(str(filepath), algorithm="md5")
        assert isinstance(h, str)
        assert len(h) == 32

    def test_hash_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            file_hash("/nonexistent.txt")


class TestListFiles:
    def test_list_files(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a", encoding="utf-8")
        (tmp_dir / "b.txt").write_text("b", encoding="utf-8")
        (tmp_dir / "c.py").write_text("c", encoding="utf-8")
        result = list_files(str(tmp_dir))
        assert len(result) == 3

    def test_list_files_with_pattern(self, tmp_dir):
        (tmp_dir / "a.txt").write_text("a", encoding="utf-8")
        (tmp_dir / "b.py").write_text("b", encoding="utf-8")
        result = list_files(str(tmp_dir), pattern="*.txt")
        assert len(result) == 1

    def test_list_files_recursive(self, tmp_dir):
        sub = tmp_dir / "sub"
        sub.mkdir()
        (tmp_dir / "a.txt").write_text("a", encoding="utf-8")
        (sub / "b.txt").write_text("b", encoding="utf-8")
        result = list_files(str(tmp_dir), pattern="*.txt", recursive=True)
        assert len(result) == 2

    def test_list_files_nonexistent_dir(self):
        with pytest.raises(FileNotFoundError):
            list_files("/nonexistent")

    def test_list_files_not_a_dir(self, tmp_dir):
        filepath = tmp_dir / "file.txt"
        filepath.write_text("x", encoding="utf-8")
        with pytest.raises(ValueError, match="Not a directory"):
            list_files(str(filepath))


class TestGetFileInfo:
    def test_get_file_info(self, tmp_dir):
        filepath = tmp_dir / "info.txt"
        filepath.write_text("hello", encoding="utf-8")
        info = get_file_info(str(filepath))
        assert info["name"] == "info.txt"
        assert info["extension"] == ".txt"
        assert info["size"] == 5
        assert info["is_file"] is True
        assert info["is_dir"] is False

    def test_get_file_info_nonexistent(self):
        with pytest.raises(FileNotFoundError):
            get_file_info("/nonexistent.txt")


class TestMergeFiles:
    def test_merge_files(self, tmp_dir):
        f1 = tmp_dir / "file1.txt"
        f2 = tmp_dir / "file2.txt"
        f1.write_text("hello", encoding="utf-8")
        f2.write_text("world", encoding="utf-8")
        output = tmp_dir / "merged.txt"
        result = merge_files([str(f1), str(f2)], str(output))
        assert result == "hello\nworld"
        assert output.read_text(encoding="utf-8") == "hello\nworld"

    def test_merge_files_custom_separator(self, tmp_dir):
        f1 = tmp_dir / "a.txt"
        f2 = tmp_dir / "b.txt"
        f1.write_text("a", encoding="utf-8")
        f2.write_text("b", encoding="utf-8")
        output = tmp_dir / "merged.txt"
        result = merge_files([str(f1), str(f2)], str(output), separator=" | ")
        assert result == "a | b"

    def test_merge_empty_list_raises(self, tmp_dir):
        with pytest.raises(ValueError, match="No files"):
            merge_files([], str(tmp_dir / "out.txt"))
