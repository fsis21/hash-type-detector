import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from hashtool import detect, md5


def test_md5_known_value():
    assert md5("hello") == "5d41402abc4b2a76b9719d911017c592"


def test_md5_empty_string():
    assert md5("") == "d41d8cd98f00b204e9800998ecf8427e"


def test_detect_md5_ntlm():
    assert detect("5d41402abc4b2a76b9719d911017c592") == ["MD5", "NTLM"]


def test_detect_sha1():
    assert detect("aaf4c61ddcc5e8a2dabede0f3b482cd9aea9434d") == ["SHA-1"]


def test_detect_sha256():
    value = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"
    assert detect(value) == ["SHA-256"]


def test_detect_unknown():
    assert detect("abc123") == []


def test_detect_strips_whitespace():
    assert detect("  5d41402abc4b2a76b9719d911017c592  ") == ["MD5", "NTLM"]


def test_detect_empty_raises():
    with pytest.raises(ValueError):
        detect("   ")
