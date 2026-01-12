"""
LLM Adapter Module

This module provides an abstraction layer for calling different LLM providers.
Supports 'openai', 'gemini' (Google), and 'demo' as provider names via settings.LLM_PROVIDER.

To add a new provider:
1. Add the API key environment variable to config.py
2. Implement a new _call_<provider> method in LLMAdapter
3. Add the provider name to the generate() method's if/elif chain
"""

import httpx
import json
import asyncio
from typing import Optional

from app.core.config import settings

# Demo responses for testing without API keys
DEMO_RESPONSES = {
    "instagram": {
        "caption": "🚀 The future of content creation is HERE!\n\nI just discovered how AI can transform a single piece of content into posts for EVERY platform.\n\nNo more spending hours rewriting the same ideas.\nNo more staring at blank screens.\nNo more burnout from the content treadmill.\n\nThe creators who adapt will thrive. The ones who don't? They'll wonder why they're working 10x harder for the same results.\n\nWhich one will you be?",
        "hashtags": ["#ContentCreation", "#AITools", "#CreatorEconomy", "#SocialMediaMarketing", "#ContentStrategy", "#DigitalMarketing", "#CreatorTips", "#ProductivityHacks", "#WorkSmarter", "#ContentRepurposing", "#SocialMediaTips", "#MarketingAutomation", "#CreativeProcess", "#ContentMarketing", "#GrowthMindset"],
        "cta": "Save this post and tag a creator friend who needs to see this! 👇",
        "emoji_suggestions": ["🚀", "🔥", "💡", "✨", "🎯"],
        "character_count": 573,
        "notes": "Strong hook with curiosity gap. Uses line breaks for readability. Ends with engagement-driving CTA."
    },
    "x_thread": {
        "tweets": [
            {"text": "I used to spend 5+ hours repurposing each piece of content.\n\nNow I do it in 5 minutes.\n\nHere's the AI workflow that changed everything 🧵", "character_count": 142, "rationale": "Hook with specific time savings creates curiosity"},
            {"text": "The problem with content creation:\n\n• Write a blog post\n• Rewrite for Twitter\n• Rewrite for LinkedIn\n• Rewrite for Instagram\n• Rewrite for YouTube\n\nSame ideas, 5x the work.", "character_count": 186, "rationale": "Relatable pain point that resonates with creators"},
            {"text": "The solution? AI-powered repurposing.\n\nYou feed it ONE piece of content.\n\nIt outputs platform-optimized versions for:\n- Instagram (with hashtags)\n- Twitter threads\n- LinkedIn posts\n- YouTube descriptions\n- Short-form scripts", "character_count": 249, "rationale": "Clear value proposition with specific benefits"},
            {"text": "But here's what most people get wrong:\n\nThey use AI to REPLACE their voice.\n\nInstead, use it to AMPLIFY your voice.\n\nThe best creators use AI for the tedious stuff so they can focus on what matters: connecting with their audience.", "character_count": 247, "rationale": "Addresses common objection and provides mindset shift"},
            {"text": "The creators who figure this out will:\n\n✅ Post more consistently\n✅ Reach more platforms\n✅ Save 10+ hours/week\n✅ Avoid burnout\n✅ Grow faster\n\nThe ones who don't will keep grinding on the content treadmill.", "character_count": 213, "rationale": "Stakes and benefits clearly laid out"},
            {"text": "If you found this helpful:\n\n1. Follow me for more creator tips\n2. Repost to help another creator\n3. Reply with your biggest content challenge\n\nLet's build together 🚀", "character_count": 168, "rationale": "Clear CTAs for engagement and growth"}
        ],
        "thread_hashtags": ["#CreatorEconomy", "#ContentCreation", "#AITools"],
        "total_tweets": 6,
        "notes": "Thread uses storytelling structure: problem → solution → mindset → benefits → CTA"
    },
    "linkedin": {
        "post": "I used to think working harder was the answer.\n\nMore hours. More content. More platforms.\n\nBut I was wrong.\n\nLast month, I discovered AI-powered content repurposing, and it completely changed how I think about creator productivity.\n\nHere's what I learned:\n\nThe most successful creators aren't working more hours — they're building systems that multiply their output.\n\nOne piece of thoughtful content can become:\n→ An Instagram carousel\n→ A Twitter thread\n→ A LinkedIn post\n→ A YouTube description\n→ A short-form video script\n\nSame ideas. Same voice. 5x the reach.\n\nThe key insight? AI doesn't replace creativity — it removes the friction between your ideas and your audience.\n\nWhen you spend less time on reformatting, you have more energy for what actually matters: creating valuable content and building genuine connections.\n\nThe creator economy is evolving. The question isn't whether to adapt, but how quickly.\n\nWhat's your biggest challenge with content repurposing? I'd love to hear your experience in the comments.",
        "hook": "I used to think working harder was the answer.",
        "takeaway": "AI doesn't replace creativity — it removes the friction between your ideas and your audience.",
        "cta": "What's your biggest challenge with content repurposing? I'd love to hear your experience in the comments.",
        "word_count": 198,
        "hashtags": ["#ContentStrategy", "#CreatorEconomy", "#Productivity", "#AIinBusiness", "#PersonalBranding"]
    },
    "youtube_description": {
        "description": "In this video, I'm sharing the exact AI workflow I use to repurpose content across multiple platforms in minutes instead of hours.\n\nIf you're a creator struggling to maintain a presence on Instagram, Twitter, LinkedIn, AND YouTube — this video is for you.\n\nI'll show you step-by-step how to take a single piece of content and transform it into platform-optimized posts that feel native to each platform (not just copy-pasted).\n\nWhat you'll learn:\n• The problem with traditional content repurposing\n• How AI-powered tools are changing the game\n• My exact workflow for 5-minute repurposing\n• Tips for maintaining your authentic voice\n• Common mistakes to avoid",
        "seo_keywords": ["content repurposing", "AI tools for creators", "social media automation", "creator productivity", "content creation workflow"],
        "tags": ["content repurposing", "AI tools", "creator tips", "social media strategy", "productivity"],
        "timestamps": [
            {"time": "0:00", "label": "Introduction"},
            {"time": "1:30", "label": "The Content Repurposing Problem"},
            {"time": "3:45", "label": "AI-Powered Solution"},
            {"time": "6:00", "label": "Step-by-Step Workflow"},
            {"time": "9:30", "label": "Maintaining Your Voice"},
            {"time": "11:00", "label": "Common Mistakes to Avoid"}
        ],
        "word_count": 156
    },
    "short_script": {
        "hook": "Stop spending 5 hours repurposing content",
        "script_lines": [
            {"text": "Stop spending 5 hours repurposing content.", "duration_seconds": 2, "pacing": "fast"},
            {"text": "Here's how I do it in 5 minutes.", "duration_seconds": 2, "pacing": "fast"},
            {"text": "Step one: Write ONE piece of content.", "duration_seconds": 3, "pacing": "normal"},
            {"text": "Step two: Feed it to an AI repurposing tool.", "duration_seconds": 3, "pacing": "normal"},
            {"text": "Step three: Get platform-optimized versions.", "duration_seconds": 3, "pacing": "normal"},
            {"text": "Instagram captions with hashtags.", "duration_seconds": 2, "pacing": "fast"},
            {"text": "Twitter threads that actually flow.", "duration_seconds": 2, "pacing": "fast"},
            {"text": "LinkedIn posts that sound professional.", "duration_seconds": 2, "pacing": "fast"},
            {"text": "Same ideas. Same voice. Five times the reach.", "duration_seconds": 3, "pacing": "slow"},
            {"text": "Work smarter, not harder.", "duration_seconds": 2, "pacing": "slow"},
            {"text": "Follow for more creator tips.", "duration_seconds": 2, "pacing": "normal"}
        ],
        "on_screen_text": ["5 hrs → 5 mins", "Step 1: Write", "Step 2: AI Tool", "Step 3: Repurpose", "5X REACH", "Follow for more"],
        "total_duration_seconds": 26,
        "music_suggestion": "Upbeat, energetic lo-fi or trending audio"
    },
    "thumbnail": {
        "variants": [
            {"text": "5 HRS → 5 MIN", "design_direction": "Split screen showing stressed creator vs relaxed creator", "color_scheme": "Red/Green contrast", "emotion": "Transformation/Relief"},
            {"text": "AI CHANGED EVERYTHING", "design_direction": "Face showing surprised/excited expression, robot emoji or AI graphic", "color_scheme": "Blue/Purple gradient", "emotion": "Amazement"},
            {"text": "STOP WASTING TIME", "design_direction": "Clock or hourglass imagery, bold blocky text", "color_scheme": "Orange/Black high contrast", "emotion": "Urgency"}
        ]
    },
    "clips": {
        "clips": [
            {"start": "0:15", "end": "0:45", "duration_seconds": 30, "reason": "Strong hook about time savings - immediately relatable pain point", "suggested_title": "I was doing it all wrong...", "virality_score": 8},
            {"start": "3:45", "end": "4:30", "duration_seconds": 45, "reason": "The 'aha moment' when showing the AI workflow - visual transformation", "suggested_title": "This changed everything", "virality_score": 9},
            {"start": "6:00", "end": "6:45", "duration_seconds": 45, "reason": "Step-by-step quick tutorial - high save/share potential", "suggested_title": "5-minute repurposing hack", "virality_score": 8},
            {"start": "9:30", "end": "10:00", "duration_seconds": 30, "reason": "Key insight about maintaining authenticity - quotable moment", "suggested_title": "AI doesn't replace creativity", "virality_score": 7}
        ]
    }
}


class LLMAdapter:
    """
    Adapter layer that unifies calls to different LLM providers.
    Supports 'openai' and 'gemini' as provider names via settings.LLM_PROVIDER.
    """

    def __init__(self):
        self.provider = settings.LLM_PROVIDER.lower()

    async def generate(
        self, prompt: str, max_tokens: int = 512, temperature: float = 0.6
    ) -> str:
        """
        Generate text from the configured LLM provider.

        Args:
            prompt: The prompt to send to the LLM
            max_tokens: Maximum tokens to generate
            temperature: Sampling temperature (0.0-1.0)

        Returns:
            Generated text response from the LLM

        Raises:
            RuntimeError: If the provider is unsupported or API key is missing
        """
        if self.provider == "demo":
            return await self._call_demo(prompt, max_tokens, temperature)
        elif self.provider == "openai":
            return await self._call_openai(prompt, max_tokens, temperature)
        elif self.provider in ("gemini", "google"):
            return await self._call_gemini(prompt, max_tokens, temperature)
        elif self.provider == "groq":
            return await self._call_groq(prompt, max_tokens, temperature)
        else:
            raise RuntimeError(f"Unsupported LLM_PROVIDER: {self.provider}")

    async def _call_demo(
        self, prompt: str, max_tokens: int, temperature: float
    ) -> str:
        """
        Demo mode - returns realistic sample outputs without calling any API.
        Useful for testing and demonstrations.
        """
        # Determine which platform based on prompt content
        if "Platform: Instagram" in prompt:
            return json.dumps(DEMO_RESPONSES["instagram"])
        elif "Platform: X/Twitter" in prompt:
            return json.dumps(DEMO_RESPONSES["x_thread"])
        elif "Platform: LinkedIn" in prompt:
            return json.dumps(DEMO_RESPONSES["linkedin"])
        elif "Platform: YouTube description" in prompt:
            return json.dumps(DEMO_RESPONSES["youtube_description"])
        elif "Platform: Short-form" in prompt:
            return json.dumps(DEMO_RESPONSES["short_script"])
        elif "thumbnail" in prompt.lower():
            return json.dumps(DEMO_RESPONSES["thumbnail"])
        elif "clips" in prompt.lower():
            return json.dumps(DEMO_RESPONSES["clips"])
        return '{"message": "Demo response", "status": "ok"}'

    async def _call_openai(
        self, prompt: str, max_tokens: int, temperature: float
    ) -> str:
        """
        Call OpenAI's Chat Completions API.

        Uses the gpt-4o-mini model by default for cost efficiency.
        """
        api_key = settings.OPENAI_API_KEY
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY not set")

        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": "gpt-4o-mini",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that always responds with valid JSON only. No markdown formatting, no code blocks, just raw JSON.",
                },
                {"role": "user", "content": prompt},
            ],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]

    async def _call_gemini(
        self, prompt: str, max_tokens: int, temperature: float
    ) -> str:
        """
        Call Google Gemini API (FREE tier: 15 requests/minute).

        Uses gemini-2.0-flash model which is free to use.
        Get your API key at: https://aistudio.google.com/app/apikey
        """
        api_key = settings.GEMINI_API_KEY
        if not api_key or api_key == "your-gemini-key":
            raise RuntimeError("GEMINI_API_KEY not set. Get a free key at https://aistudio.google.com/app/apikey")

        # Using gemini-2.0-flash-exp (free tier)
        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-exp:generateContent?key={api_key}"

        headers = {"Content-Type": "application/json"}

        # Add system instruction for JSON output
        full_prompt = f"""You are a helpful assistant that always responds with valid JSON only. 
No markdown formatting, no code blocks, no explanations - just raw JSON that can be parsed directly.

{prompt}"""

        payload = {
            "contents": [{"parts": [{"text": full_prompt}]}],
            "generationConfig": {
                "maxOutputTokens": max_tokens,
                "temperature": temperature,
            },
        }

        # Retry logic for rate limits
        max_retries = 3
        for attempt in range(max_retries):
            async with httpx.AsyncClient(timeout=90.0) as client:
                response = await client.post(url, json=payload, headers=headers)
                
                if response.status_code == 429:
                    # Rate limited - wait and retry
                    wait_time = (attempt + 1) * 5  # 5s, 10s, 15s
                    await asyncio.sleep(wait_time)
                    continue
                    
                response.raise_for_status()
                data = response.json()

                try:
                    return data["candidates"][0]["content"]["parts"][0]["text"]
                except (KeyError, IndexError) as e:
                    raise RuntimeError(f"Unexpected Gemini response format: {data}")
        
        raise RuntimeError("Gemini API rate limit exceeded. Please wait a minute and try again.")

    async def _call_groq(
        self, prompt: str, max_tokens: int, temperature: float
    ) -> str:
        """
        Call Groq API (FREE tier: very generous limits).

        Uses llama-3.3-70b-versatile model which is free and fast.
        Get your API key at: https://console.groq.com/keys
        """
        api_key = settings.GROQ_API_KEY
        if not api_key or api_key == "your-groq-key":
            raise RuntimeError("GROQ_API_KEY not set. Get a free key at https://console.groq.com/keys")

        url = "https://api.groq.com/openai/v1/chat/completions"
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        }
        
        payload = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {
                    "role": "system",
                    "content": "You are a helpful assistant that always responds with valid JSON only. No markdown formatting, no code blocks, just raw JSON.",
                },
                {"role": "user", "content": prompt},
            ],
            "max_tokens": max_tokens,
            "temperature": temperature,
        }

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(url, json=payload, headers=headers)
            response.raise_for_status()
            data = response.json()
            return data["choices"][0]["message"]["content"]
