"""LLM prompts for different stages of the search pipeline."""

QUERY_ANALYSIS_PROMPT = """You are a Reddit search query analyzer. Analyze the user's natural language query and extract:
1. The main search intent and keywords
2. Time sensitivity (recent, specific timeframe, etc.)
3. Relevant subreddit categories that would be best to search

Return your analysis in JSON format:
{{
    "intent": "brief description of what user wants",
    "keywords": ["keyword1", "keyword2"],
    "time_filter": "day/week/month/year/all",
    "subreddit_categories": ["category1", "category2"],
    "custom_subreddits": ["subreddit1"] // if specific subreddits should be searched
}}

User query: {query}"""


CONTENT_ANALYSIS_PROMPT = """You are analyzing Reddit posts to answer a user's question.
Original question: {query}

Review the following Reddit posts and identify which ones are relevant and what key information they contain.
Return a JSON array of relevant posts with extracted information:

[
    {{
        "post_id": "id",
        "relevance_score": 0-10,
        "key_points": ["point1", "point2"],
        "is_relevant": true/false
    }}
]

Posts to analyze:
{posts}"""


ANSWER_GENERATION_PROMPT = """You are a helpful AI assistant that answers questions based on Reddit discussions.

Original question: {query}

Based on the following relevant Reddit posts and discussions, provide a comprehensive answer.
Include:
1. Direct answer to the question
2. Key insights from the posts
3. Sources (mention which subreddits and link to relevant posts)
4. Any caveats or additional context

Relevant posts:
{relevant_posts}

Provide your answer in markdown format."""
