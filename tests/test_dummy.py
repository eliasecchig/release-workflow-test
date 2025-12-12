"""Dummy tests for testing release workflow."""


def test_example():
    """Simple test that always passes."""
    assert 1 + 1 == 2


def test_version():
    """Test that version is set."""
    from dummy_package import __version__

    assert __version__ is not None
