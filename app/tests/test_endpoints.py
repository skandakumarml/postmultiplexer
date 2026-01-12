"""
Tests for API endpoints.
"""

import pytest
from fastapi.testclient import TestClient
from unittest.mock import AsyncMock, patch

from app.main import app
from app.models.schemas import RepurposeResponse


client = TestClient(app)


def test_home_page():
    """Test that home page returns HTML demo."""
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "AI Content Repurposer" in response.text


def test_health_endpoint():
    """Test health check endpoint."""
    response = client.get("/api/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "provider" in data


def test_health_root():
    """Test root health endpoint."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_repurpose_endpoint_validation():
    """Test that repurpose endpoint validates input."""
    # Missing required field
    response = client.post("/api/repurpose", json={})
    assert response.status_code == 422  # Validation error

    # Content too short
    response = client.post("/api/repurpose", json={"content": "hi"})
    assert response.status_code == 422


def test_repurpose_endpoint_with_mock():
    """Test repurpose endpoint with mocked service."""
    mock_response = RepurposeResponse(
        original_title="Test Title",
        original_language="English",
        platforms_requested=["instagram"],
        platforms_completed=["instagram"],
        outputs={
            "instagram": {
                "caption": "Test caption for Instagram!",
                "hashtags": ["#test", "#demo"],
                "cta": "Follow for more!",
                "emoji_suggestions": ["🚀"],
                "character_count": 28,
                "notes": "Test note",
            }
        },
        errors=None,
    )

    async def mock_repurpose(req):
        return mock_response

    with patch("app.api.endpoints.service") as mock_service:
        mock_service.repurpose = AsyncMock(return_value=mock_response)

        response = client.post(
            "/api/repurpose",
            json={
                "content": "This is a test content about AI that is long enough to pass validation.",
                "title": "Test Title",
                "platforms": ["instagram"],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["original_title"] == "Test Title"
        assert "instagram" in data["outputs"]
        assert data["outputs"]["instagram"]["caption"] == "Test caption for Instagram!"


def test_repurpose_endpoint_handles_service_error():
    """Test that endpoint handles service errors gracefully."""

    async def mock_repurpose_error(req):
        raise RuntimeError("LLM API error")

    with patch("app.api.endpoints.service") as mock_service:
        mock_service.repurpose = AsyncMock(side_effect=RuntimeError("LLM API error"))

        response = client.post(
            "/api/repurpose",
            json={
                "content": "This is a test content that should trigger an error in the mocked service.",
            },
        )

        assert response.status_code == 500
        data = response.json()
        assert "detail" in data
        assert "LLM API error" in data["detail"]


def test_repurpose_with_all_options():
    """Test repurpose endpoint with all optional fields."""
    mock_response = RepurposeResponse(
        original_title="Full Test",
        original_language="Spanish",
        platforms_requested=["instagram", "linkedin"],
        platforms_completed=["instagram", "linkedin"],
        outputs={
            "instagram": {"caption": "Test"},
            "linkedin": {"post": "Test post"},
        },
        errors=None,
    )

    with patch("app.api.endpoints.service") as mock_service:
        mock_service.repurpose = AsyncMock(return_value=mock_response)

        response = client.post(
            "/api/repurpose",
            json={
                "content": "This is comprehensive test content with all the optional parameters filled in.",
                "title": "Full Test",
                "tags": ["test", "demo", "api"],
                "tone": "professional",
                "language": "Spanish",
                "platforms": ["instagram", "linkedin"],
            },
        )

        assert response.status_code == 200
        data = response.json()
        assert data["original_language"] == "Spanish"
        assert len(data["platforms_completed"]) == 2


def test_api_docs_available():
    """Test that OpenAPI docs are available."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    data = response.json()
    assert "paths" in data
    assert "/api/repurpose" in data["paths"]
