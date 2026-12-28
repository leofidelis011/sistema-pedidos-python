import pytest
from projeto_final.produto import Produto

@pytest.fixture
def mouse():
    return Produto("Logitech A02", 80, 10)

@pytest.fixture
def teclado():
    return Produto("Shark X82 HE", 150, 5)

@pytest.fixture
def cabo():
    return Produto("HDMI", 10, 3)

@pytest.fixture
def monitor():
    return Produto("AOC AGON 144Hz", 850, 8)