"""The package skeleton imports and reports a version."""


def test_import_and_version():
    import immuno

    assert isinstance(immuno.__version__, str)
    assert immuno.__version__
