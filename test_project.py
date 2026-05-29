from project import ADD,SUB,MULT,DIV


def test_ADD():
    assert ADD(6, 5) == 11
    assert ADD(-3,3) == 0

def test_SUB():
    assert  SUB(9, 5) == 4

def test_MULT():
    assert MULT(3, 6) == 18

def test_DIV():
    assert DIV(2, 2) == 1
    assert DIV(6, 0) == "Error:Division By Zero Not Possible"
