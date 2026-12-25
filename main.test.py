## tets de la focntion
import utils.calcule as calc
def test_somme():
    assert calc.somme(2, 3) == 5
    assert calc.somme(-1, 1) == 0
    assert calc.somme(0, 0) == 0