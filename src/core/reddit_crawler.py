"""Reddit crawler using PRAW (Python Reddit API Wrapper)."""
import praw
from typing import List, Dict, Any
from datetime import datetime

from config import Settings


class RedditCrawler:
    """Crawler for searching and extracting Reddit posts and comments."""

    def __init__(self):
        """Initialize the Reddit crawler with PRAW."""
        self.reddit = praw.Reddit(
            client_id=Settings.REDDIT_CLIENT_ID,
            client_secret=Settings.REDDIT_CLIENT_SECRET,
            user_agent=Settings.REDDIT_USER_AGENT
        )
        print(f"Initialized Reddit crawler (read-only mode)")

    def search_subreddit(
        self,
        subreddit_name: str,
        query: str,
        time_filter: str = 'month',
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Search a subreddit for posts matching the query.

        Args:
            subreddit_name: Name of the subreddit to search
            query: Search query string
            time_filter: Time filter (hour, day, week, month, year, all)
            limit: Maximum number of posts to retrieve

        Returns:
            List of post dictionaries
        """
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []

            print(f"Searching r/{subreddit_name} for: '{query}'...")

            # Search the subreddit
            search_results = subreddit.search(
                query,
                time_filter=time_filter,
                limit=limit
            )

            for submission in search_results:
                post_data = self._extract_post_data(submission)
                posts.append(post_data)

            print(f"  Found {len(posts)} posts in r/{subreddit_name}")
            return posts

        except Exception as e:
            print(f"Error searching r/{subreddit_name}: {e}")
            return []

    def get_hot_posts(
        self,
        subreddit_name: str,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get hot posts from a subreddit.

        Args:
            subreddit_name: Name of the subreddit
            limit: Maximum number of posts to retrieve

        Returns:
            List of post dictionaries
        """
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []

            print(f"Getting hot posts from r/{subreddit_name}...")

            for submission in subreddit.hot(limit=limit):
                post_data = self._extract_post_data(submission)
                posts.append(post_data)

            print(f"  Retrieved {len(posts)} hot posts from r/{subreddit_name}")
            return posts

        except Exception as e:
            print(f"Error getting hot posts from r/{subreddit_name}: {e}")
            return []

    def get_new_posts(
        self,
        subreddit_name: str,
        limit: int = 50
    ) -> List[Dict[str, Any]]:
        """Get new posts from a subreddit.

        Args:
            subreddit_name: Name of the subreddit
            limit: Maximum number of posts to retrieve

        Returns:
            List of post dictionaries
        """
        try:
            subreddit = self.reddit.subreddit(subreddit_name)
            posts = []

            print(f"Getting new posts from r/{subreddit_name}...")

            for submission in subreddit.new(limit=limit):
                post_data = self._extract_post_data(submission)
                posts.append(post_data)

            print(f"  Retrieved {len(posts)} new posts from r/{subreddit_name}")
            return posts

        except Exception as e:
            print(f"Error getting new posts from r/{subreddit_name}: {e}")
            return []

    def _extract_post_data(self, submission) -> Dict[str, Any]:
        """Extract relevant data from a Reddit submission.

        Args:
            submission: PRAW Submission object

        Returns:
            Dictionary containing post data
        """
        # Get top comments
        submission.comment_sort = 'top'
        submission.comments.replace_more(limit=0)  # Remove "MoreComments" objects
        top_comments = []

        for comment in submission.comments[:Settings.MAX_COMMENTS_PER_POST]:
            if hasattr(comment, 'body'):
                top_comments.append({
                    'author': str(comment.author) if comment.author else '[deleted]',
                    'body': comment.body,
                    'score': comment.score,
                    'created_utc': datetime.fromtimestamp(comment.created_utc).isoformat()
                })

        return {
            'id': submission.id,
            'title': submission.title,
            'selftext': submission.selftext,
            'author': str(submission.author) if submission.author else '[deleted]',
            'subreddit': str(submission.subreddit),
            'score': submission.score,
            'upvote_ratio': submission.upvote_ratio,
            'num_comments': submission.num_comments,
            'created_utc': datetime.fromtimestamp(submission.created_utc).isoformat(),
            'url': f"https://reddit.com{submission.permalink}",
            'link_flair_text': submission.link_flair_text,
            'is_self': submission.is_self,
            'top_comments': top_comments
        }

    def search_multiple_subreddits(
        self,
        subreddit_names: List[str],
        query: str,
        time_filter: str = 'month',
        limit_per_subreddit: int = 50
    ) -> List[Dict[str, Any]]:
        """Search multiple subreddits for posts matching the query.

        Args:
            subreddit_names: List of subreddit names to search
            query: Search query string
            time_filter: Time filter (hour, day, week, month, year, all)
            limit_per_subreddit: Maximum number of posts per subreddit

        Returns:
            Combined list of post dictionaries from all subreddits
        """
        all_posts = []

        for subreddit_name in subreddit_names:
            posts = self.search_subreddit(
                subreddit_name,
                query,
                time_filter,
                limit_per_subreddit
            )
            all_posts.extend(posts)

        # Sort by score (most upvoted first)
        all_posts.sort(key=lambda x: x['score'], reverse=True)

        print(f"\nTotal posts collected: {len(all_posts)}")
        return all_posts

    def search_with_keywords(
        self,
        subreddit_names: List[str],
        keywords: List[str],
        time_filter: str = 'month',
        limit_per_subreddit: int = 50
    ) -> List[Dict[str, Any]]:
        """Search subreddits using multiple keywords.

        Args:
            subreddit_names: List of subreddit names to search
            keywords: List of keywords to search for
            time_filter: Time filter
            limit_per_subreddit: Maximum number of posts per subreddit

        Returns:
            Combined list of post dictionaries
        """
        # Combine keywords into a search query
        query = ' '.join(keywords)

        return self.search_multiple_subreddits(
            subreddit_names,
            query,
            time_filter,
            limit_per_subreddit
        )
