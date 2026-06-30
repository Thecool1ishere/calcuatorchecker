from calculator import add

def test_add():
    assert add(2,3) == 5
    assert add(-1,1) == 0
    assert add(0,0) == 0
    assert add(3,0) == 3
    assert add(-3,-4) == -7


def test_add_floats():
    assert add(10.5,11.6) == 22.1