import pytest

@pytest.mark.smoke
@pytest.mark.skip
def test_firstProgram():
    msg = "hello world"
    assert msg == "hi, This is mine"


@pytest.mark.xfail
def test_addition():
    a=3
    assert a+3 == 6