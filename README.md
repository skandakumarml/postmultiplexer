# PostMultiplexer

🚀 **PostMultiplexer** — Transform long-form content (blog posts, transcripts, video scripts) into platform-optimized social posts for creators.

![Demo](https://img.shields.io/badge/Demo-Live-brightgreen) ![Python](https://img.shields.io/badge/Python-3.10+-blue) ![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green) ![License](https://img.shields.io/badge/License-MIT-yellow)

## Features

- **FastAPI Backend** with async `/api/repurpose` endpoint
- **Multi-LLM Support** — OpenAI, Google Gemini, **Groq (Recommended - Free!)**, Demo mode
- **Platform-Specific Prompts** for Instagram, X/Twitter, LinkedIn, YouTube, Shorts, Thumbnails, Clips
- **Beautiful Web Demo** with formatted output cards and copy-to-clipboard
- **Tests, Docker, CI** included

## Supported Platforms

| Platform | Output |
|----------|--------|
| Instagram | Caption, hashtags (up to 30), CTA, emoji suggestions |
| X/Twitter | Thread (3-8 tweets), hashtags, rationale per tweet |
| LinkedIn | Professional post, hook, takeaway, CTA |
| YouTube | Description, SEO keywords, timestamps |
| Short Script | TikTok/Reels/Shorts script with timing and on-screen text |
| Thumbnail | 3 text variants with design direction |
| Clips | Suggested timestamps for short-form clips |

## Quickstart (Local)

### 1. Clone and Setup

```bash
git clone <your-repo-url>
cd postmultiplexer

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your API key
# RECOMMENDED: Use Groq (free tier, fast, no credit card required!)
# Get your free API key at: https://console.groq.com/keys

LLM_PROVIDER=groq
GROQ_API_KEY=your-groq-api-key

# Alternatives:
# LLM_PROVIDER=openai  (requires paid API credits)
# LLM_PROVIDER=gemini  (has rate limits)
# LLM_PROVIDER=demo    (static responses for testing)
```

### 3. Run the Server

```bash
uvicorn app.main:app --reload --port 8000
```

### 4. Access the App

- **Demo UI**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/api/health

## API Usage

### POST /api/repurpose

**Request:**

```json
{
  "content": "Long form article or transcript text here...",
  "title": "How to Grow on YouTube",
  "tags": ["youtube", "growth", "creator"],
  "tone": "conversational",
  "language": "English",
  "platforms": ["instagram", "x_thread", "linkedin"]
}
```

**Response:**

```json
{
  "original_title": "How to Grow on YouTube",
  "original_language": "English",
  "platforms_requested": ["instagram", "x_thread", "linkedin"],
  "platforms_completed": ["instagram", "x_thread", "linkedin"],
  "outputs": {
    "instagram": {
      "caption": "🚀 Want to grow on YouTube in 2025? Here's what nobody tells you...",
      "hashtags": ["#YouTube", "#CreatorTips", "#GrowthHacks"],
      "cta": "Save this for later! 📌",
      "emoji_suggestions": ["🚀", "📈", "🎯"],
      "character_count": 156,
      "notes": "Strong hook with emoji"
    },
    "x_thread": {
      "tweets": [
        {
          "text": "I grew from 0 to 100K subscribers in 12 months. Here's the exact playbook (thread):",
          "character_count": 89,
          "rationale": "Hook with specific numbers creates curiosity"
        }
      ],
      "thread_hashtags": ["#YouTube", "#CreatorEconomy"],
      "total_tweets": 5,
      "notes": "Numbered thread format for easy reading"
    },
    "linkedin": {
      "post": "The creator economy is evolving faster than ever...",
      "hook": "Most creators fail because they focus on the wrong metrics",
      "takeaway": "Consistency beats virality every time",
      "cta": "What's your biggest YouTube challenge? Comment below 👇"
    }
  },
  "errors": null
}
```

### Example curl

```bash
curl -X POST "http://localhost:8000/api/repurpose" \
  -H "Content-Type: application/json" \
  -d '{
    "content": "YouTube growth in 2025 requires consistency, audience-first thinking, and short-form repurposing. The algorithm rewards creators who understand viewer behavior and deliver value in the first few seconds.",
    "title": "How to Grow on YouTube",
    "tags": ["youtube", "growth"],
    "platforms": ["instagram", "x_thread", "linkedin"]
  }'
```

## Docker

### Using Docker Compose (Recommended)

```bash
# Build and run
docker-compose up --build

# Run in background
docker-compose up -d
```

### Using Docker Directly

```bash
# Build image
docker build -t postmultiplexer .

# Run container
docker run -p 8000:8000 \
  -e LLM_PROVIDER=groq \
  -e GROQ_API_KEY=your-key \
  postmultiplexer
```

## Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest app/tests/test_endpoints.py

# Run with coverage
pytest --cov=app
```

## Project Structure

```
postmultiplexer/
├── app/
│   ├── api/
│   │   └── endpoints.py      # FastAPI routes
│   ├── core/
│   │   ├── config.py         # Settings and env vars
│   │   ├── llm_adapter.py    # LLM provider abstraction
│   │   ├── prompts.py        # Platform-specific prompts
│   │   └── repurpose_service.py  # Main service logic
│   ├── models/
│   │   └── schemas.py        # Pydantic models
│   ├── web/
│   │   ├── static/
│   │   └── templates.py      # HTML templates
│   ├── tests/
│   │   ├── test_endpoints.py
│   │   └── test_repurpose.py
│   └── main.py               # FastAPI app
├── examples/
│   ├── sample_blog.txt
│   └── sample_transcript.txt
├── .github/workflows/
│   └── ci.yml
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## How It Works

1. **API receives content** via POST request
2. **RepurposeService** formats prompts using platform-specific templates
3. **LLMAdapter** sends prompts to configured provider (Groq/OpenAI/Gemini)
4. **JSON responses** are parsed and validated
5. **Beautiful formatted outputs** displayed in the web UI with copy buttons

## Web UI Features

- 🎨 **Platform-specific colored cards** (Instagram gradient, Twitter black, LinkedIn blue, etc.)
- 📋 **One-click copy buttons** for each piece of content
- 🏷️ **Hashtags as styled pills/badges**
- 🐦 **Twitter threads** displayed as individual tweet cards with character counts
- ⏱️ **Timestamps and clips** with timing information
- 📱 **Responsive design** for mobile and desktop

## Configuration

### Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `LLM_PROVIDER` | LLM provider (`groq`, `openai`, `gemini`, `demo`) | `openai` |
| `GROQ_API_KEY` | Groq API key (recommended - free!) | - |
| `OPENAI_API_KEY` | OpenAI API key | - |
| `GEMINI_API_KEY` | Google Gemini API key | - |
| `PORT` | Server port | `8000` |
| `LOG_LEVEL` | Logging level | `info` |

### LLM Provider Comparison

| Provider | Cost | Speed | Quality | Setup |
|----------|------|-------|---------|-------|
| **Groq** ⭐ | Free | Very Fast | Excellent | Easy |
| OpenAI | Paid | Fast | Excellent | Easy |
| Gemini | Free (rate limited) | Medium | Good | Easy |
| Demo | Free | Instant | Static | None |

### Switching LLM Providers

Edit ONE file to switch providers:

```bash
# In .env file
LLM_PROVIDER=groq    # Recommended (free, fast)
LLM_PROVIDER=openai  # Requires paid credits
LLM_PROVIDER=gemini  # Free but rate limited
LLM_PROVIDER=demo    # Static responses for testing
```

Or add a new provider by implementing a `_call_<provider>` method in `app/core/llm_adapter.py`.

## Extending

### Adding a New Platform

1. Add prompt template in `app/core/prompts.py`:

```python
PROMPTS["new_platform"] = (
    BASE_INSTRUCTION +
    "\n\nPlatform: New Platform. Constraints:\n"
    "- Your constraints here\n"
    "Output JSON schema: {...}\n"
)
```

2. That's it! The platform will automatically be available.

### Adding a New LLM Provider

1. Add API key to `app/core/config.py`
2. Implement `_call_<provider>` method in `app/core/llm_adapter.py`
3. Add provider to the `generate()` method's routing logic

## Resume / Demo

See `RESUME_BLURBS.md` for:
- Resume bullet points
- 2-minute interview demo script

## License

MIT License - see [LICENSE](LICENSE)

---

Built with ❤️ for creators

**Tech Stack:** Python 3.10+ • FastAPI • Groq/OpenAI/Gemini • Pydantic • Docker • GitHub Actions
