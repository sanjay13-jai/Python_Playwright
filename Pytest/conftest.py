import  pytest

@pytest.fixture(scope='session')

def preSetup():
    print("Doing PreSetup")