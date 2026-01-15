"""Test configuration for pytest."""

import pytest


@pytest.fixture
def api_token():
    """Fixture providing a test API token."""
    return "test_phrase_api_token_12345"


@pytest.fixture
def project_id():
    """Fixture providing a test project ID."""
    return "abc123def456"


@pytest.fixture
def key_id():
    """Fixture providing a test key ID."""
    return "key123"


@pytest.fixture
def locale_id():
    """Fixture providing a test locale ID."""
    return "en"
