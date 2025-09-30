def test_import():
    import importlib
    m = importlib.import_module('ipymariadb.magic')
    assert hasattr(m, 'mariadb')
