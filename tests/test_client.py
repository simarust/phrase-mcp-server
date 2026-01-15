"""Tests for Phrase API client."""

import pytest
from phrase_mcp_server.client import PhraseAPIClient


@pytest.mark.asyncio
async def test_client_initialization_with_token():
    """Test client can be initialized with a token."""
    client = PhraseAPIClient(api_token="test_token")
    assert client.api_token == "test_token"
    await client.close()


@pytest.mark.asyncio
async def test_client_requires_token():
    """Test client raises error without token."""
    import os
    # Temporarily remove env var if it exists
    old_token = os.environ.pop("PHRASE_API_TOKEN", None)
    
    try:
        with pytest.raises(ValueError, match="Phrase API token is required"):
            PhraseAPIClient()
    finally:
        if old_token:
            os.environ["PHRASE_API_TOKEN"] = old_token
