"""File operation utilities."""

import os
import json
import csv
import hashlib
from pathlib import Path


def read_text_file(filepath):
    """Read and return the contents of a text file."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not path.is_file():
        raise ValueError(f"Not a file: {filepath}")
    return path.read_text(encoding='utf-8')


def write_text_file(filepath, content):
    """Write content to a text file, creating directories if needed."""
    if not isinstance(content, str):
        raise TypeError("Content must be a string")
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def read_json_file(filepath):
    """Read and parse a JSON file."""
    content = read_text_file(filepath)
    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        raise ValueError(f"Invalid JSON in {filepath}: {e}")


def write_json_file(filepath, data, indent=2):
    """Write data to a JSON file."""
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
    except TypeError as e:
        raise TypeError(f"Data is not JSON serializable: {e}")


def read_csv_file(filepath):
    """Read a CSV file and return a list of dictionaries."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    if not path.is_file():
        raise ValueError(f"Not a file: {filepath}")
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv_file(filepath, data, fieldnames=None):
    """Write a list of dictionaries to a CSV file."""
    if not isinstance(data, list):
        raise TypeError(f"Data must be a list, got {type(data).__name__}")
    if not data:
        raise ValueError("Data cannot be empty")
    for i, item in enumerate(data):
        if not isinstance(item, dict):
            raise TypeError(
                f"Each data item must be a dict, got {type(item).__name__} at index {i}"
            )
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)


def file_hash(filepath, algorithm='sha256'):
    """Compute the hash of a file's contents."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    try:
        hash_obj = hashlib.new(algorithm)
    except ValueError:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}")
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            hash_obj.update(chunk)
    return hash_obj.hexdigest()


def list_files(directory, pattern='*', recursive=False):
    """List files in a directory matching a pattern."""
    path = Path(directory)
    if not path.exists():
        raise FileNotFoundError(f"Directory not found: {directory}")
    if not path.is_dir():
        raise ValueError(f"Not a directory: {directory}")
    if recursive:
        return sorted([str(p) for p in path.rglob(pattern) if p.is_file()])
    return sorted([str(p) for p in path.glob(pattern) if p.is_file()])


def get_file_info(filepath):
    """Return a dictionary with file metadata."""
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {filepath}")
    stat = path.stat()
    return {
        'name': path.name,
        'extension': path.suffix,
        'size': stat.st_size,
        'is_file': path.is_file(),
        'is_dir': path.is_dir(),
        'parent': str(path.parent),
    }


def merge_files(filepaths, output_path, separator='\n'):
    """Merge multiple text files into one."""
    if not filepaths:
        raise ValueError("No files to merge")
    contents = []
    for fp in filepaths:
        contents.append(read_text_file(fp))
    merged = separator.join(contents)
    write_text_file(output_path, merged)
    return merged
