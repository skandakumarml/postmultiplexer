"""
Repurpose Service Module

Main service that orchestrates content repurposing across platforms.
"""

import json
import re
from typing import Any, Dict, List, Optional

from app.core.llm_adapter import LLMAdapter
from app.core.prompts import PROMPTS
from app.models.schemas import RepurposeRequest, RepurposeResponse


class RepurposeService:
    """
    Service for repurposing content across multiple platforms.

    This service:
    1. Takes source content and metadata
    2. Formats prompts for each requested platform
    3. Calls the LLM adapter
    4. Parses and validates JSON responses
    5. Returns structured outputs
    """

    def __init__(self):
        self.llm = LLMAdapter()

    async def _call_prompt(
        self, key: str, variables: Dict[str, Any]
    ) -> Dict[str, Any]:
        """
        Call LLM with a specific platform prompt.

        Args:
            key: Platform key (e.g., 'instagram', 'x_thread')
            variables: Template variables to fill in the prompt

        Returns:
            Parsed JSON response from the LLM

        Raises:
            RuntimeError: If LLM returns invalid JSON
        """
        template = PROMPTS[key]
        prompt = template.format(**variables)

        # Call LLM with appropriate token limit for platform
        max_tokens = 1200 if key in ("x_thread", "short_script") else 800
        raw = await self.llm.generate(prompt, max_tokens=max_tokens)

        # Parse JSON response
        return self._parse_json_response(raw)

    def _parse_json_response(self, raw: str) -> Dict[str, Any]:
        """
        Parse JSON from LLM response with fallback heuristics.

        Args:
            raw: Raw string response from LLM

        Returns:
            Parsed JSON as dictionary

        Raises:
            RuntimeError: If JSON parsing fails after all attempts
        """
        # Clean up common issues
        cleaned = raw.strip()

        # Remove markdown code blocks if present
        if cleaned.startswith("```"):
            # Remove opening ```json or ```
            cleaned = re.sub(r"^```(?:json)?\s*\n?", "", cleaned)
            # Remove closing ```
            cleaned = re.sub(r"\n?```\s*$", "", cleaned)

        # First attempt: direct parse
        try:
            return json.loads(cleaned)
        except json.JSONDecodeError:
            pass

        # Second attempt: find JSON object in response
        json_match = re.search(r"\{[\s\S]*\}", cleaned)
        if json_match:
            try:
                return json.loads(json_match.group(0))
            except json.JSONDecodeError:
                pass

        # Third attempt: find JSON array and wrap it
        array_match = re.search(r"\[[\s\S]*\]", cleaned)
        if array_match:
            try:
                return {"data": json.loads(array_match.group(0))}
            except json.JSONDecodeError:
                pass

        # All parsing attempts failed
        raise RuntimeError(
            f"LLM returned invalid JSON and fallback parsing failed. Raw response: {raw[:500]}"
        )

    async def repurpose(self, req: RepurposeRequest) -> RepurposeResponse:
        """
        Repurpose content for multiple platforms.

        Args:
            req: Request containing source content and configuration

        Returns:
            Response with outputs for each requested platform
        """
        # Prepare template variables
        variables = {
            "content": req.content,
            "title": req.title or "Untitled",
            "tags": ", ".join(req.tags) if req.tags else "",
            "tone": req.tone or "conversational",
            "language": req.language or "English",
        }

        outputs: Dict[str, Any] = {}
        errors: Dict[str, str] = {}

        # Default to all platforms if none specified
        platforms: List[str] = req.platforms or list(PROMPTS.keys())

        # Process each platform
        for platform in platforms:
            if platform not in PROMPTS:
                errors[platform] = f"Unknown platform: {platform}"
                continue

            try:
                parsed = await self._call_prompt(platform, variables)
                outputs[platform] = parsed
            except Exception as e:
                errors[platform] = str(e)
                # Continue processing other platforms even if one fails
                continue

        # Build response
        response = RepurposeResponse(
            original_title=req.title,
            original_language=req.language,
            platforms_requested=platforms,
            platforms_completed=list(outputs.keys()),
            outputs=outputs,
            errors=errors if errors else None,
        )

        return response

    async def repurpose_single(
        self, platform: str, content: str, title: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Repurpose content for a single platform.

        Convenience method for single-platform repurposing.

        Args:
            platform: Target platform
            content: Source content
            title: Optional content title

        Returns:
            Platform-specific output dictionary
        """
        variables = {
            "content": content,
            "title": title or "Untitled",
            "tags": "",
            "tone": "conversational",
            "language": "English",
        }
        return await self._call_prompt(platform, variables)
