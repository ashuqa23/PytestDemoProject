import pytest

"""
@pytest.fixture()
def setup():
    print("it will execute first")
    yield
    print("it will execute in last ")
"""

@pytest.mark.usefixtures("setup")
class TestExample:

  def test_fixtureDemo(self):
      print("I will execute after the setup method")


  def test_fixtureDemo1(self):
      print("I will execute after the setup method1")

  def test_fixtureDemo2(self):
      print("I will execute after the setup method2")


  def test_fixtureDemo3(self):
      print("I will execute after the setup method3")