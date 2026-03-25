"""Tests for the FastReact backend application."""
import os
import sys
import asyncio
from pathlib import Path

current = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(current))

import pytest
from httpx import AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health():
    """Health endpoint should return status ok."""
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


@pytest.mark.asyncio
async def test_create_item():
    """POST /items no longer supported; keep for historical reference."""
    # The `create_item` demo endpoint was removed. This test is retained as
    # documentation but intentionally does not exercise the API.
    assert True
