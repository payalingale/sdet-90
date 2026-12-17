import os
import pytest
from config import load_config


@pytest.fixture(scope='session',autouse=True)
def config():
    return load_config(os.environ)
