from recados.validaciones import recado_valido


def test_recado_normal():
    assert recado_valido("Hola a todos")


def test_recado_vacio():
    assert not recado_valido("   ")


def test_recado_muy_largo():
    assert not recado_valido("a" * 281)
