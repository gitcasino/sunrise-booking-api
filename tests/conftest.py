import os
import tempfile

# Point the app at a throwaway database so tests never touch the local default.
_db_dir = tempfile.mkdtemp(prefix="sunrise_test_")
os.environ["DATABASE_PATH"] = os.path.join(_db_dir, "sunrise.db")

import pytest
from fastapi.testclient import TestClient

from sunrise_booking_api.main import app


@pytest.fixture
def client():
    """TestClient that triggers the app lifespan (DB initialization)."""
    with TestClient(app) as c:
        yield c
