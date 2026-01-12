"""
Pydantic Schemas for API Request/Response Models
"""

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class RepurposeRequest(BaseModel):
    """Request model for content repurposing."""

    content: str = Field(
        ...,
        description="Source content to repurpose (blog post, transcript, description)",
        min_length=10,
    )
    title: Optional[str] = Field(
        None, description="Optional title for the content"
    )
    tags: Optional[List[str]] = Field(
        default_factory=list, description="Optional tags/keywords for context"
    )
    tone: Optional[str] = Field(
        "conversational",
        description="Desired tone: conversational, professional, casual, formal, humorous",
    )
    language: Optional[str] = Field(
        "English", description="Target language for output"
    )
    platforms: Optional[List[str]] = Field(
        None,
        description="List of platforms to generate for. If not specified, generates for all platforms.",
    )

    class Config:
        json_schema_extra = {
            "example": {
                "content": "Today we're going to talk about how to grow on YouTube in 2025. The algorithm has changed significantly...",
                "title": "How to Grow on YouTube in 2025",
                "tags": ["youtube", "growth", "creator"],
                "tone": "conversational",
                "language": "English",
                "platforms": ["instagram", "x_thread", "linkedin"],
            }
        }


class PlatformOutput(BaseModel):
    """Generic platform output wrapper."""

    data: Dict[str, Any]


class RepurposeResponse(BaseModel):
    """Response model for content repurposing."""

    original_title: Optional[str] = Field(
        None, description="Original title from request"
    )
    original_language: Optional[str] = Field(
        None, description="Original language from request"
    )
    platforms_requested: Optional[List[str]] = Field(
        None, description="Platforms that were requested"
    )
    platforms_completed: Optional[List[str]] = Field(
        None, description="Platforms that were successfully processed"
    )
    outputs: Dict[str, Any] = Field(
        ..., description="Platform-specific outputs"
    )
    errors: Optional[Dict[str, str]] = Field(
        None, description="Any errors encountered during processing"
    )

    class Config:
        json_schema_extra = {
            "example": {
                "original_title": "How to Grow on YouTube",
                "original_language": "English",
                "platforms_requested": ["instagram", "x_thread"],
                "platforms_completed": ["instagram", "x_thread"],
                "outputs": {
                    "instagram": {
                        "caption": "🚀 Want to grow on YouTube? Here's what nobody tells you...",
                        "hashtags": ["#youtube", "#creator", "#growth"],
                        "cta": "Save this for later! 📌",
                        "emoji_suggestions": ["🚀", "📈", "🎯"],
                        "character_count": 156,
                        "notes": "Strong hook with emoji",
                    },
                    "x_thread": {
                        "tweets": [
                            {
                                "text": "I grew from 0 to 100K subscribers in 12 months. Here's the exact playbook (thread):",
                                "character_count": 89,
                                "rationale": "Hook with specific numbers",
                            }
                        ],
                        "thread_hashtags": ["#YouTube", "#CreatorEconomy"],
                        "total_tweets": 5,
                        "notes": "Numbered thread format",
                    },
                },
                "errors": None,
            }
        }


class HealthResponse(BaseModel):
    """Health check response model."""

    status: str
    provider: str
