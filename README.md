# Reddit AI Search Crawler

An intelligent Reddit search crawler that dynamically determines which subreddits to crawl based on natural language queries, then uses AI to analyze and synthesize answers from relevant discussions.

## Features

- **Natural Language Queries**: Ask questions in plain English
- **Smart Subreddit Selection**: AI automatically determines the best subreddits to search
- **Dynamic Crawling**: Uses Reddit API (PRAW) to fetch posts and comments
- **AI-Powered Analysis**: Filters relevant content and extracts key insights
- **Comprehensive Answers**: Generates detailed responses with sources and citations
- **Multiple Modes**: Interactive CLI or single-query execution

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure API Credentials

1. **Reddit API** - Get credentials from https://www.reddit.com/prefs/apps
   - Create a new app (type: script)
   - Note your client ID and secret

2. **Google Gemini API** - Get API key from https://aistudio.google.com/apikey
   - Go to Google AI Studio
   - Click "Get API Key"
   - Create or select a project
   - Copy your API key

3. **Create `.env` file**:
```bash
cp .env.example .env
```

4. **Edit `.env`** with your credentials:
```bash
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_client_secret_here
REDDIT_USER_AGENT=RedditAICrawler/1.0

GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

### 3. Run the Crawler

**Interactive mode:**
```bash
python main.py
```

**Single query:**
```bash
python main.py "Are there any recent SWE internship opportunities?"
```

## Usage Examples

```bash
# Career questions
python main.py "Are there any recent SWE internship opportunities?"

# Learning resources
python main.py "What are the best resources for learning Python?"

# Product discussions
python main.py "What do people think about the latest iPhone?"

# Career advice
python main.py "Any advice on switching from finance to tech?"
```

## Project Structure

```
reddit-ai-crawler/
├── main.py                 # Entry point
├── src/
│   ├── search_engine.py   # Main orchestrator
│   └── core/
│       ├── llm_agent.py      # LLM integration
│       └── reddit_crawler.py # Reddit API wrapper
├── config/
│   ├── settings.py        # Configuration
│   └── prompts.py         # LLM prompts
├── docs/
│   └── README.md          # Detailed documentation
├── .env.example           # Environment template
├── .env                   # Your credentials (gitignored)
└── requirements.txt       # Dependencies
```

## How It Works

1. **Query Analysis**: Google Gemini analyzes your question to extract keywords, intent, and determine relevant subreddits
2. **Reddit Crawling**: PRAW searches determined subreddits for matching posts and comments
3. **Content Filtering**: Gemini analyzes posts to identify the most relevant information
4. **Answer Generation**: Gemini synthesizes findings into a comprehensive answer with sources

## Configuration

### Subreddit Categories

Customize subreddit mappings in `config/settings.py`:

```python
SUBREDDIT_CATEGORIES = {
    'internship': ['cscareerquestions', 'internships', 'csMajors', ...],
    'job': ['cscareerquestions', 'forhire', 'jobs', ...],
    # Add your own categories
}
```

### Crawler Settings

Adjust in `.env`:
```bash
MAX_POSTS_PER_SUBREDDIT=50     # Posts per subreddit
MAX_COMMENTS_PER_POST=10       # Top comments to include
POST_TIME_FILTER=month         # hour/day/week/month/year/all
```

### Gemini Models

Available models:
- **gemini-2.5-flash** (default) - Fast, cost-effective, great for most tasks
- **gemini-2.5-pro** - Higher quality reasoning and analysis
- **gemini-1.5-pro** - Previous generation pro model
- **gemini-1.5-flash** - Previous generation flash model

Change in `.env`:
```bash
GEMINI_MODEL=gemini-2.5-pro  # for higher quality
```

## Output

Results are saved as JSON files:
```
reddit_search_<query_intent>.json
```

Contains:
- Original query and analysis
- Subreddits searched
- All posts and comments
- Generated answer

## Documentation

See [docs/README.md](docs/README.md) for:
- Detailed setup instructions
- Architecture overview
- API configuration guides
- Troubleshooting
- Advanced usage

## Limitations

- **Rate Limits**: Reddit API has rate limits
- **Token Limits**: Large result sets may be truncated
- **Search Quality**: Depends on Reddit's search API
- **API Costs**: Gemini API usage incurs costs (though free tier is generous)

## Privacy & Ethics

- Read-only access (no posting/voting)
- Respects Reddit's API terms of service
- No user data collection beyond search results
- Use responsibly

## License

MIT License
