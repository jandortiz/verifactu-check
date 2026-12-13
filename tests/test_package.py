import os


def test_package_can_be_imported():
    import verifactu_check

    assert verifactu_check.__name__ == "verifactu_checkers"
