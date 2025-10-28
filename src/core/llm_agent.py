"""LLM agent for query analysis and answer generation."""
import json
from typing import Dict, List, Any, Optional

from google import genai
from config import (
    Settings,
    QUERY_ANALYSIS_PROMPT,
    CONTENT_ANALYSIS_PROMPT,
    ANSWER_GENERATION_PROMPT
)


class LLMAgent:
    """Agent that uses Google Gemini for query understanding and answer generation."""

    def __init__(self):
        """Initialize the LLM agent with Google Gemini."""
        self.client = genai.Client(api_key=Settings.GEMINI_API_KEY)
        self.model = Settings.GEMINI_MODEL

    def _call_llm(self, prompt: str, response_format: Optional[str] = None) -> str:
        """Call the Gemini LLM with the given prompt.

        Args:
            prompt: The prompt to send to the LLM
            response_format: Optional format type ('json_object' for structured output)

        Returns:
            The LLM's response as a string
        """
        # Configure generation parameters
        config_kwargs = {}

        if response_format == 'json_object':
            # Request JSON format in the prompt for better results
            prompt = f"{prompt}\n\nIMPORTANT: Return your response as valid JSON only, with no additional text."
            config_kwargs['response_mime_type'] = 'application/json'

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=genai.types.GenerateContentConfig(**config_kwargs) if config_kwargs else None
        )

        return response.text

    def analyze_query(self, query: str) -> Dict[str, Any]:
        """Analyze the user's query to determine search parameters.

        Args:
            query: The user's natural language query

        Returns:
            Dictionary containing:
                - intent: The search intent
                - keywords: List of keywords to search for
                - time_filter: Time period to filter by
                - subreddit_categories: Categories of subreddits to search
                - custom_subreddits: Specific subreddits to search
        """
        prompt = QUERY_ANALYSIS_PROMPT.format(query=query)
        response = self._call_llm(prompt, response_format='json_object')

        try:
            analysis = json.loads(response)
            return analysis
        except json.JSONDecodeError as e:
            print(f"Error parsing query analysis: {e}")
            print(f"Raw response: {response}")
            # Return default analysis if parsing fails
            return {
                "intent": query,
                "keywords": query.split(),
                "time_filter": "month",
                "subreddit_categories": ["default"],
                "custom_subreddits": []
            }

    def get_relevant_subreddits(self, analysis: Dict[str, Any]) -> List[str]:
        """Get relevant subreddits based on query analysis.

        Args:
            analysis: The query analysis dictionary

        Returns:
            List of subreddit names to search
        """
        subreddits = set()

        # Add custom subreddits if specified
        if analysis.get('custom_subreddits'):
            subreddits.update(analysis['custom_subreddits'])

        # Add subreddits from categories
        categories = analysis.get('subreddit_categories', ['default'])
        for category in categories:
            if category in Settings.SUBREDDIT_CATEGORIES:
                subreddits.update(Settings.SUBREDDIT_CATEGORIES[category])

        # If no subreddits found, use default
        if not subreddits:
            subreddits.update(Settings.SUBREDDIT_CATEGORIES['default'])

        return list(subreddits)

    def analyze_posts(self, query: str, posts: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Analyze Reddit posts to determine relevance and extract key information.

        Args:
            query: The original user query
            posts: List of Reddit post dictionaries

        Returns:
            List of relevant posts with extracted information
        """
        if not posts:
            return []

        # Format posts for analysis
        posts_text = json.dumps(posts[:20], indent=2)  # Limit to 20 posts to avoid token limits

        prompt = CONTENT_ANALYSIS_PROMPT.format(
            query=query,
            posts=posts_text
        )

        response = self._call_llm(prompt, response_format='json_object')

        try:
            # Try to parse as JSON
            result = json.loads(response)
            # Handle case where response is wrapped in an object
            if isinstance(result, dict) and 'posts' in result:
                analysis = result['posts']
            elif isinstance(result, dict) and 'analysis' in result:
                analysis = result['analysis']
            elif isinstance(result, list):
                analysis = result
            else:
                # If it's a dict with post IDs as keys, convert to list
                analysis = list(result.values()) if isinstance(result, dict) else []

            # Filter for relevant posts
            relevant = [p for p in analysis if p.get('is_relevant', False)]
            return relevant

        except json.JSONDecodeError as e:
            print(f"Error parsing content analysis: {e}")
            print(f"Raw response: {response}")
            # Return all posts as potentially relevant if parsing fails
            return [{"post_id": p.get('id', ''), "relevance_score": 5, "key_points": [], "is_relevant": True}
                    for p in posts[:10]]

    def generate_answer(self, query: str, relevant_posts: List[Dict[str, Any]]) -> str:
        """Generate a comprehensive answer based on relevant Reddit posts.

        Args:
            query: The original user query
            relevant_posts: List of relevant posts with analysis

        Returns:
            A formatted answer in markdown
        """
        if not relevant_posts:
            return f"I couldn't find any relevant Reddit discussions about: {query}"

        # Format relevant posts for the prompt
        posts_text = json.dumps(relevant_posts, indent=2)

        prompt = ANSWER_GENERATION_PROMPT.format(
            query=query,
            relevant_posts=posts_text
        )

        answer = self._call_llm(prompt)
        return answer

    def process_search_results(self, query: str, posts_data: List[Dict[str, Any]]) -> str:
        """Complete search pipeline: analyze posts and generate answer.

        Args:
            query: The user's query
            posts_data: List of Reddit posts

        Returns:
            Generated answer based on the posts
        """
        print(f"\nAnalyzing {len(posts_data)} posts for relevance...")
        relevant_posts = self.analyze_posts(query, posts_data)

        print(f"Found {len(relevant_posts)} relevant posts.")
        print("\nGenerating answer...")

        answer = self.generate_answer(query, relevant_posts)
        return answer
