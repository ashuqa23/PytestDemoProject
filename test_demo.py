import pytest

@pytest.mark.smoke
def test_firstProgram():
    print("hello world")


def test_firstProgram1():
    print("Hello Gee")

def test_crossbrowser(crossBrowser):
    print(crossBrowser)

def test_crossbrowser1(crossBrowser):
    print(crossBrowser[1])