from greet import greet


def test_greet_basic():
    assert greet("World") == "Hello, World!"


def test_greet_default():
    assert greet("World") == "Hello, World!"
    assert greet("Marino") == "Hello, Marino!"
