"""
Tests for the repurpose service and core logic.
"""

import pytest
from unittest.mock import AsyncMock, patch

from app.core.repurpose_service import RepurposeService
from app.models.schemas import RepurposeRequest


@pytest.fixture
def sample_request():
    """Create a sample repurpose request."""
    return RepurposeRequest(
        content="This is a test content about AI and machine learning. "
        "We discuss how AI is transforming content creation and helping creators "
        "reach wider audiences with automated tools.",
        title="AI for Creators",
        tags=["ai", "creators", "automation"],
        tone="conversational",
        language="English",
        platforms=["instagram", "x_thread"],
    )


@pytest.fixture
def mock_llm_response():
    """Mock LLM responses for different platforms."""
    return {
        "instagram": '{"caption":"🚀 AI is changing the game for creators!","hashtags":["#AI","#Creators","#ContentCreation"],"cta":"Save this for later!","emoji_suggestions":["🚀","🤖","✨"],"character_count":45,"notes":"Strong hook with emoji"}',
        "x_thread": '{"tweets":[{"text":"AI is transforming how creators work. Here\'s what you need to know (thread):","character_count":78,"rationale":"Hook with promise of value"}],"thread_hashtags":["#AI","#CreatorEconomy"],"total_tweets":1,"notes":"Numbered thread"}',
        "linkedin": '{"post":"The creator economy is evolving...","hook":"AI is here","takeaway":"Embrace automation","cta":"What do you think?","word_count":50,"hashtags":["#AI"]}',
        "youtube_description": '{"description":"In this video...","seo_keywords":["AI","creators"],"tags":["AI"],"timestamps":[{"time":"0:00","label":"Intro"}],"word_count":30}',
        "short_script": '{"hook":"Stop scrolling!","script_lines":[{"text":"AI is changing everything","duration_seconds":3,"pacing":"fast"}],"on_screen_text":["AI = Future"],"total_duration_seconds":30,"music_suggestion":"upbeat"}',
        "thumbnail": '{"variants":[{"text":"AI SECRETS","design_direction":"Bold text","color_scheme":"Blue/Orange","emotion":"Excited"}]}',
        "clips": '{"clips":[{"start":"0:30","end":"1:00","duration_seconds":30,"reason":"Key insight","suggested_title":"The AI Secret","virality_score":8}]}',
    }


@pytest.mark.asyncio
async def test_repurpose_service_with_mock(sample_request, mock_llm_response):
    """Test repurpose service with mocked LLM responses."""

    async def fake_generate(prompt, max_tokens=800):
        # Determine which platform based on prompt content
        if "Platform: Instagram" in prompt:
            return mock_llm_response["instagram"]
        elif "Platform: X/Twitter" in prompt:
            return mock_llm_response["x_thread"]
        elif "Platform: LinkedIn" in prompt:
            return mock_llm_response["linkedin"]
        elif "Platform: YouTube" in prompt:
            return mock_llm_response["youtube_description"]
        elif "Platform: Short-form" in prompt:
            return mock_llm_response["short_script"]
        elif "thumbnail" in prompt.lower():
            return mock_llm_response["thumbnail"]
        elif "clips" in prompt.lower():
            return mock_llm_response["clips"]
        return '{"ok": true}'

    with patch.object(
        RepurposeService, "__init__", lambda self: None
    ):
        service = RepurposeService()
        service.llm = AsyncMock()
        service.llm.generate = fake_generate

        result = await service.repurpose(sample_request)

        assert result.original_title == "AI for Creators"
        assert result.original_language == "English"
        assert "instagram" in result.outputs
        assert "x_thread" in result.outputs
        assert result.outputs["instagram"]["caption"].startswith("🚀")
        assert len(result.outputs["instagram"]["hashtags"]) > 0


@pytest.mark.asyncio
async def test_repurpose_single_platform(mock_llm_response):
    """Test repurposing for a single platform."""

    async def fake_generate(prompt, max_tokens=800):
        return mock_llm_response["linkedin"]

    with patch.object(
        RepurposeService, "__init__", lambda self: None
    ):
        service = RepurposeService()
        service.llm = AsyncMock()
        service.llm.generate = fake_generate

        result = await service.repurpose_single(
            platform="linkedin",
            content="Test content about professional growth",
            title="Professional Growth Tips",
        )

        assert "post" in result
        assert "takeaway" in result


@pytest.mark.asyncio
async def test_json_parsing_with_markdown():
    """Test that JSON parsing handles markdown code blocks."""
    service = RepurposeService()

    # Test with markdown code block wrapper
    raw_with_markdown = '```json\n{"caption": "Test", "hashtags": []}\n```'
    result = service._parse_json_response(raw_with_markdown)
    assert result["caption"] == "Test"

    # Test with plain JSON
    raw_plain = '{"caption": "Test2", "hashtags": ["#test"]}'
    result = service._parse_json_response(raw_plain)
    assert result["caption"] == "Test2"


@pytest.mark.asyncio
async def test_json_parsing_fallback():
    """Test JSON parsing fallback for embedded JSON."""
    service = RepurposeService()

    # Test with extra text around JSON
    raw_with_text = 'Here is the response: {"data": "value"} Hope this helps!'
    result = service._parse_json_response(raw_with_text)
    assert result["data"] == "value"


def test_parse_json_invalid():
    """Test that invalid JSON raises RuntimeError."""
    service = RepurposeService()

    with pytest.raises(RuntimeError) as exc_info:
        service._parse_json_response("This is not valid JSON at all")

    assert "invalid JSON" in str(exc_info.value).lower()


@pytest.mark.asyncio
async def test_repurpose_handles_unknown_platform(sample_request):
    """Test that unknown platforms are handled gracefully."""

    async def fake_generate(prompt, max_tokens=800):
        return '{"ok": true}'

    sample_request.platforms = ["instagram", "unknown_platform"]

    with patch.object(
        RepurposeService, "__init__", lambda self: None
    ):
        service = RepurposeService()
        service.llm = AsyncMock()
        service.llm.generate = fake_generate

        result = await service.repurpose(sample_request)

        # Should complete instagram but error on unknown
        assert "instagram" in result.platforms_completed or result.errors
        if result.errors:
            assert "unknown_platform" in result.errors


@pytest.mark.asyncio
async def test_repurpose_all_platforms(mock_llm_response):
    """Test repurposing for all platforms when none specified."""

    call_count = 0

    async def fake_generate(prompt, max_tokens=800):
        nonlocal call_count
        call_count += 1
        if "Platform: Instagram" in prompt:
            return mock_llm_response["instagram"]
        elif "Platform: X/Twitter" in prompt:
            return mock_llm_response["x_thread"]
        elif "Platform: LinkedIn" in prompt:
            return mock_llm_response["linkedin"]
        elif "Platform: YouTube" in prompt:
            return mock_llm_response["youtube_description"]
        elif "Platform: Short-form" in prompt:
            return mock_llm_response["short_script"]
        elif "thumbnail" in prompt.lower():
            return mock_llm_response["thumbnail"]
        elif "clips" in prompt.lower():
            return mock_llm_response["clips"]
        return '{"ok": true}'

    request = RepurposeRequest(
        content="Test content for all platforms",
        platforms=None,  # Should default to all
    )

    with patch.object(
        RepurposeService, "__init__", lambda self: None
    ):
        service = RepurposeService()
        service.llm = AsyncMock()
        service.llm.generate = fake_generate

        result = await service.repurpose(request)

        # Should have called LLM for each platform
        assert call_count == 7  # All 7 platforms
        assert len(result.outputs) == 7
