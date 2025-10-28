"""Main Reddit AI search engine orchestrator."""
import json
from typing import Dict, Any

from config import Settings
from src.core import LLMAgent, RedditCrawler


class RedditSearchEngine:
    """Orchestrates the Reddit AI search pipeline."""

    def __init__(self):
        """Initialize the search engine components."""
        # Validate configuration
        Settings.validate()

        # Initialize components
        self.llm_agent = LLMAgent()
        self.reddit_crawler = RedditCrawler()

    def search(self, query: str, save_results: bool = True) -> str:
        """Execute a complete search pipeline.

        Args:
            query: Natural language search query
            save_results: Whether to save results to a JSON file

        Returns:
            Generated answer based on Reddit discussions
        """
        print("=" * 80)
        print("REDDIT AI SEARCH")
        print("=" * 80)
        print(f"\nQuery: {query}\n")

        # Step 1: Analyze the query
        print("Step 1: Analyzing query...")
        analysis = self.llm_agent.analyze_query(query)

        print(f"\nQuery Analysis:")
        print(f"  Intent: {analysis.get('intent', 'N/A')}")
        print(f"  Keywords: {', '.join(analysis.get('keywords', []))}")
        print(f"  Time Filter: {analysis.get('time_filter', 'month')}")

        # Step 2: Determine relevant subreddits
        subreddits = self.llm_agent.get_relevant_subreddits(analysis)
        print(f"\nSearching subreddits: {', '.join([f'r/{s}' for s in subreddits[:5]])}")
        if len(subreddits) > 5:
            print(f"  ... and {len(subreddits) - 5} more")

        # Step 3: Crawl Reddit
        print(f"\nStep 2: Crawling Reddit...")
        posts = self.reddit_crawler.search_with_keywords(
            subreddit_names=subreddits,
            keywords=analysis.get('keywords', [query]),
            time_filter=analysis.get('time_filter', 'month'),
            limit_per_subreddit=Settings.MAX_POSTS_PER_SUBREDDIT
        )

        if not posts:
            return "No posts found matching your query. Try different keywords or subreddits."

        # Step 4: Generate answer using AI
        print(f"\nStep 3: Generating AI-powered answer...")
        answer = self.llm_agent.process_search_results(query, posts)

        # Save results if requested
        if save_results:
            self._save_results(query, analysis, subreddits, posts, answer)

        return answer

    def _save_results(
        self,
        query: str,
        analysis: Dict[str, Any],
        subreddits: list,
        posts: list,
        answer: str
    ) -> None:
        """Save search results to a JSON file.

        Args:
            query: Original query
            analysis: Query analysis
            subreddits: Subreddits searched
            posts: Posts found
            answer: Generated answer
        """
        results = {
            'query': query,
            'analysis': analysis,
            'subreddits_searched': subreddits,
            'total_posts_found': len(posts),
            'answer': answer,
            'posts': posts
        }

        filename = f"reddit_search_{analysis.get('intent', 'query').replace(' ', '_')[:30]}.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        print(f"\nResults saved to: {filename}")
