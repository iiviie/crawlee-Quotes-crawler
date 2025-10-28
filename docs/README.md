# Reddit AI Search Crawler

An intelligent Reddit crawler that uses AI to search Reddit dynamically based on natural language queries. Ask questions in plain English, and the system will automatically determine which subreddits to search, crawl relevant posts, and generate comprehensive answers using LLMs.

## Features

- **Natural Language Queries**: Ask questions like "Are there any recent SWE internship opportunities?"
- **Intelligent Subreddit Selection**: AI automatically determines the best subreddits to search
- **Dynamic Crawling**: Uses Reddit API to search and extract relevant posts and comments
- **AI-Powered Analysis**: Google Gemini analyzes posts for relevance and extract key insights
- **Comprehensive Answers**: Generates detailed answers with sources and citations
- **Interactive & CLI Modes**: Use interactively or via command line

## Architecture

```
User Query
    ↓
AI Query Analyzer (Google Gemini)
    ↓ (determines keywords, subreddits, time filters)
Reddit Crawler (PRAW)
    ↓ (fetches posts & comments)
AI Content Analyzer (Google Gemini)
    ↓ (filters relevant content)
AI Answer Generator (Google Gemini)
    ↓
Final Answer with Sources
```

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Reddit API Credentials

1. Go to https://www.reddit.com/prefs/apps
2. Click "Create App" or "Create Another App"
3. Fill in the form:
   - **name**: RedditAICrawler (or any name)
   - **App type**: Select "script"
   - **description**: Leave blank or add description
   - **about url**: Leave blank
   - **redirect uri**: http://localhost:8080
4. Click "Create app"
5. Note your **client ID** (under the app name) and **client secret**

### 3. Set Up Google Gemini API Key

1. Go to https://aistudio.google.com/apikey
2. Sign in with your Google account
3. Click "Get API Key" or "Create API Key"
4. Create a new API key (or use existing one)
5. Copy the API key

**Note**: Gemini offers a generous free tier for testing and development.

### 4. Configure Environment Variables

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your credentials:
```bash
# Reddit API
REDDIT_CLIENT_ID=your_client_id_here
REDDIT_CLIENT_SECRET=your_client_secret_here
REDDIT_USER_AGENT=RedditAICrawler/1.0

# Google Gemini API
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.5-flash

# Crawler Settings (optional, defaults shown)
MAX_POSTS_PER_SUBREDDIT=50
MAX_COMMENTS_PER_POST=10
POST_TIME_FILTER=month  # hour, day, week, month, year, all
```

## Usage

### Interactive Mode

Run the crawler in interactive mode to ask multiple questions:

```bash
python main_reddit.py
```

Then ask questions:
```
Your question: Are there any recent SWE internship opportunities?
Your question: What are people saying about remote work in tech?
Your question: quit
```

### Single Query Mode

Run a single query from the command line:

```bash
python main_reddit.py "Are there any recent SWE internship opportunities?"
```

### Example Queries

- "Are there any recent SWE internship opportunities?"
- "What are the best resources for learning Python?"
- "What do people think about the latest iPhone release?"
- "Any advice on switching from finance to tech?"
- "What are the most recommended programming keyboards?"

## How It Works

### 1. Query Analysis
The AI analyzes your natural language query to extract:
- **Search intent**: What you're looking for
- **Keywords**: Key terms to search for
- **Time filter**: How recent the posts should be
- **Relevant subreddits**: Which subreddits to search

### 2. Reddit Crawling
Using the Reddit API (PRAW), the system:
- Searches determined subreddits
- Retrieves relevant posts and top comments
- Extracts metadata (scores, timestamps, authors)
- Ranks posts by relevance and score

### 3. Content Analysis
The AI analyzes crawled posts to:
- Determine relevance to your query
- Extract key insights and information
- Assign relevance scores

### 4. Answer Generation
Finally, the AI generates a comprehensive answer:
- Synthesizes information from multiple posts
- Provides direct answer to your question
- Includes sources and citations
- Adds context and caveats

## Output

Results are saved to JSON files with format:
```
reddit_search_results_<query_intent>.json
```

Each file contains:
- Original query
- Query analysis
- Subreddits searched
- All posts found
- Generated answer

## Configuration

### Subreddit Categories

The system maps query types to relevant subreddits. Edit `config.py` to customize:

```python
SUBREDDIT_CATEGORIES = {
    'internship': ['cscareerquestions', 'internships', 'csMajors', ...],
    'job': ['cscareerquestions', 'forhire', 'jobs', ...],
    'tech_news': ['technology', 'programming', ...],
    # Add your own categories
}
```

### Crawler Settings

Adjust in `.env`:
- `MAX_POSTS_PER_SUBREDDIT`: How many posts to fetch per subreddit
- `MAX_COMMENTS_PER_POST`: How many top comments to include
- `POST_TIME_FILTER`: Time range (hour, day, week, month, year, all)

### Gemini Models

Available models:
- **gemini-2.5-flash** (default) - Fast, cost-effective, great for most tasks
- **gemini-2.5-pro** - Higher quality reasoning and analysis
- **gemini-1.5-pro** - Previous generation pro model
- **gemini-1.5-flash** - Previous generation flash model

You can change the model in `.env`:
```bash
GEMINI_MODEL=gemini-2.5-pro  # for higher quality results
```

## Limitations

- **Reddit API Rate Limits**: Reddit API has rate limits. The crawler includes delays to respect these limits.
- **Token Limits**: Gemini has token limits. Very large result sets may be truncated.
- **Search Quality**: Results depend on Reddit's search API, which may not always return the most relevant posts.
- **Cost**: Gemini API usage incurs costs, though the free tier is generous for development and testing.

## Troubleshooting

### "Reddit API credentials not found"
- Make sure you've created a `.env` file (not `.env.example`)
- Verify your Reddit client ID and secret are correct

### "API key not found" or "Gemini API key not found"
- Ensure you've set `GEMINI_API_KEY` in `.env`
- Verify your API key is correct (get it from https://aistudio.google.com/apikey)
- Make sure there are no extra spaces or quotes around the key

### "No posts found"
- Try more general keywords
- Adjust the time filter to a longer period
- Check if the subreddits exist and have content

### Rate Limiting
- If you hit Reddit API rate limits, wait a few minutes and try again
- Reduce `MAX_POSTS_PER_SUBREDDIT` in `.env`

## Project Structure

```
.
├── main_reddit.py         # Main entry point
├── ai_agent.py           # AI/LLM integration
├── reddit_crawler.py     # Reddit API crawler
├── config.py             # Configuration and prompts
├── requirements.txt      # Python dependencies
├── .env.example         # Environment template
├── .env                 # Your credentials (not in git)
└── README_REDDIT.md     # This file
```

## Privacy & Ethics

- This tool is read-only and does not post, vote, or modify Reddit content
- Respects Reddit's API terms of service
- Does not collect or store user data beyond what's in search results
- Use responsibly and respect Reddit's community guidelines

## License

MIT License - Feel free to modify and use as needed.
