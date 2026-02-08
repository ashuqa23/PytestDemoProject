import pytest

@pytest.fixture()
def setup():
    print("it will execute first")

    yield
    print("it will execute in last")


@pytest.fixture()
def dataLoad():
    print("user profile data is being created")
    return ["rahul","Shetty","rahulshettyacademy.com"]


@pytest.fixture(params=[("chrome","Ashu"),("Firefox","Vikas"), "IE"])
def crossBrowser(request):
    return request.param