import pytest


@pytest.fixture(scope='module')
def prework():
    print("Open the module instance")
    return 3 + 2

@pytest.fixture(scope='function')
def secondWork():
    print("open the second work")
    yield
    print("close the second work")

def test_initialCheck(prework, secondWork):
    print("This is first test")
    assert prework == 5
@pytest.mark.skip
def test_secondCheck(preSetup, secondWork):
    print("This is second test")