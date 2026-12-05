from ecuaciones import resolver

def test_resolver():
    assert resolver(2, 3, 11) == 4
    assert resolver(4, -5, 15) == 5