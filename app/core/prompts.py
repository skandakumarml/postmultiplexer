"""
Prompt Templates Module

Contains production-ready prompt templates for each platform.
All prompts are designed to produce JSON-serializable outputs and are robust to different languages.

Templates use the following placeholders:
- {content}: The source content to repurpose
- {title}: Optional title of the content
- {tags}: Comma-separated tags/keywords
- {tone}: Desired tone (e.g., conversational, professional)
- {language}: Target language for output
"""

from typing import Dict

# Base instruction included in all prompts
BASE_INSTRUCTION = (
    "You are an expert content repurposing assistant specialized in creators and short-form content. "
    "Given the source content and metadata, produce platform-optimized outputs. Be concise, actionable, and creator-focused. "
    "Return output in valid JSON only. Do not include any extra commentary, markdown formatting, or code blocks. "
    "Just output raw JSON that can be parsed directly."
)

PROMPTS: Dict[str, str] = {
    "instagram": (
        BASE_INSTRUCTION
        + "\n\nPlatform: Instagram (feed/reel). Constraints:\n"
        "- Caption max 2200 characters.\n"
        "- Include a hook (first 1-3 words that grab attention), short body, 1 call-to-action (CTA).\n"
        "- Suggest up to 30 hashtags as a JSON array.\n"
        "- Provide emoji suggestions that fit the content.\n"
        "- Include any additional notes for the creator.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n"
        "Tags: {tags}\n"
        "Tone: {tone}\n"
        "Language: {language}\n\n"
        'Output JSON schema: {{"caption":string, "hashtags":[string], "cta":string, "emoji_suggestions":[string], "character_count":number, "notes":string}}\n'
    ),
    "x_thread": (
        BASE_INSTRUCTION
        + "\n\nPlatform: X/Twitter thread. Constraints:\n"
        "- Split idea into 3-8 tweets, each <=280 characters.\n"
        "- Lead tweet should be a strong hook that makes people want to read more.\n"
        "- Each tweet should flow naturally to the next.\n"
        "- For each tweet, provide a short rationale explaining why it works.\n"
        "- End with a call-to-action tweet.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n"
        "Tags: {tags}\n"
        "Tone: {tone}\n"
        "Language: {language}\n\n"
        'Output JSON schema: {{"tweets":[{{"text":string, "character_count":number, "rationale":string}}], "thread_hashtags":[string], "total_tweets":number, "notes":string}}\n'
    ),
    "linkedin": (
        BASE_INSTRUCTION
        + "\n\nPlatform: LinkedIn post (professional). Constraints:\n"
        "- 150-1000 words max. Professional yet engaging tone.\n"
        "- Start with a hook that stops the scroll.\n"
        "- Include one clear professional takeaway or lesson.\n"
        "- End with a thoughtful CTA that encourages engagement.\n"
        "- Use line breaks for readability.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n"
        "Tags: {tags}\n"
        "Tone: {tone}\n"
        "Language: {language}\n\n"
        'Output JSON schema: {{"post":string, "hook":string, "takeaway":string, "cta":string, "word_count":number, "hashtags":[string]}}\n'
    ),
    "youtube_description": (
        BASE_INSTRUCTION
        + "\n\nPlatform: YouTube description. Constraints:\n"
        "- Provide a concise 2-4 paragraph description (max 300 words).\n"
        "- First paragraph should hook viewers and summarize the video.\n"
        "- Include relevant keywords naturally for SEO.\n"
        "- Suggest 3-6 tags/keywords.\n"
        "- Suggest 3-5 timestamps with descriptive labels.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n"
        "Tags: {tags}\n"
        "Tone: {tone}\n"
        "Language: {language}\n\n"
        'Output JSON schema: {{"description":string, "seo_keywords":[string], "tags":[string], "timestamps":[{{"time":string, "label":string}}], "word_count":number}}\n'
    ),
    "short_script": (
        BASE_INSTRUCTION
        + "\n\nPlatform: Short-form video script (TikTok / Reels / Shorts). Constraints:\n"
        "- Create a 30-60 second script.\n"
        "- Write in short, punchy lines (3-10 words each).\n"
        "- Include a strong hook in the first 3 seconds.\n"
        "- Suggest on-screen text overlays.\n"
        "- Include pacing notes (fast/slow/pause).\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n"
        "Tags: {tags}\n"
        "Tone: {tone}\n"
        "Language: {language}\n\n"
        'Output JSON schema: {{"hook":string, "script_lines":[{{"text":string, "duration_seconds":number, "pacing":string}}], "on_screen_text":[string], "total_duration_seconds":number, "music_suggestion":string}}\n'
    ),
    "thumbnail": (
        BASE_INSTRUCTION
        + "\n\nTask: Suggest 3 thumbnail text variants and design direction for YouTube/social thumbnails.\n"
        "- Text should be 2-5 words max, high impact.\n"
        "- Include design direction (colors, style, facial expression if applicable).\n"
        "- Consider what makes thumbnails click-worthy.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n\n"
        'Output JSON schema: {{"variants":[{{"text":string, "design_direction":string, "color_scheme":string, "emotion":string}}]}}\n'
    ),
    "clips": (
        BASE_INSTRUCTION
        + "\n\nTask: Suggest up to 5 short clips (timestamps) ideal for Reels/Shorts/TikTok.\n"
        "- Each clip should be 15-60 seconds.\n"
        "- Focus on the most engaging, shareable moments.\n"
        "- Provide a reason why each clip would perform well.\n"
        "- Suggest a title/hook for each clip.\n\n"
        "Input Content: {content}\n"
        "Title: {title}\n\n"
        'Output JSON schema: {{"clips":[{{"start":string, "end":string, "duration_seconds":number, "reason":string, "suggested_title":string, "virality_score":number}}]}}\n'
    ),
}


def get_prompt(platform: str) -> str:
    """
    Get the prompt template for a specific platform.

    Args:
        platform: Platform name (e.g., 'instagram', 'x_thread')

    Returns:
        The prompt template string

    Raises:
        KeyError: If platform is not supported
    """
    if platform not in PROMPTS:
        raise KeyError(f"Unknown platform: {platform}. Available: {list(PROMPTS.keys())}")
    return PROMPTS[platform]


def list_platforms() -> list:
    """Return list of all supported platforms."""
    return list(PROMPTS.keys())
