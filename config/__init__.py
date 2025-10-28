"""Configuration package for Reddit AI Crawler."""
from config.settings import Settings
from config.prompts import (
    QUERY_ANALYSIS_PROMPT,
    CONTENT_ANALYSIS_PROMPT,
    ANSWER_GENERATION_PROMPT
)

__all__ = [
    'Settings',
    'QUERY_ANALYSIS_PROMPT',
    'CONTENT_ANALYSIS_PROMPT',
    'ANSWER_GENERATION_PROMPT'
]
