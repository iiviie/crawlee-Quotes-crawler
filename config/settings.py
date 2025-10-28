"""Configuration settings for Reddit AI Crawler."""
import os
from typing import Dict, List
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings:
    """Application settings and configuration."""

    # Reddit API Configuration
    REDDIT_CLIENT_ID = os.getenv('REDDIT_CLIENT_ID')
    REDDIT_CLIENT_SECRET = os.getenv('REDDIT_CLIENT_SECRET')
    REDDIT_USER_AGENT = os.getenv('REDDIT_USER_AGENT', 'RedditAICrawler/1.0')

    # LLM Configuration - Google Gemini
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    GEMINI_MODEL = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')

    # Crawler Settings
    MAX_POSTS_PER_SUBREDDIT = int(os.getenv('MAX_POSTS_PER_SUBREDDIT', '50'))
    MAX_COMMENTS_PER_POST = int(os.getenv('MAX_COMMENTS_PER_POST', '10'))
    POST_TIME_FILTER = os.getenv('POST_TIME_FILTER', 'month')

    # Subreddit mapping for different query types
    SUBREDDIT_CATEGORIES: Dict[str, List[str]] = {
        'internship': [
            'cscareerquestions',
            'internships',
            'csMajors',
            'EngineeringStudents',
            'jobs'
        ],
        'job': [
            'cscareerquestions',
            'forhire',
            'jobs',
            'JobFair',
            'csMajors'
        ],
        'tech_news': [
            'technology',
            'programming',
            'coding',
            'learnprogramming',
            'webdev'
        ],
        'career_advice': [
            'cscareerquestions',
            'careerguidance',
            'AskEngineers',
            'ITCareerQuestions'
        ],
        'default': [
            'all',
            'AskReddit'
        ]
    }

    @classmethod
    def validate(cls) -> None:
        """Validate that required configuration is present."""
        if not cls.REDDIT_CLIENT_ID or not cls.REDDIT_CLIENT_SECRET:
            raise ValueError(
                "Reddit API credentials not found. "
                "Please set REDDIT_CLIENT_ID and REDDIT_CLIENT_SECRET in .env file."
            )

        if not cls.GEMINI_API_KEY:
            raise ValueError(
                "Gemini API key not found. "
                "Please set GEMINI_API_KEY in .env file. "
                "Get your key from: https://aistudio.google.com/apikey"
            )
