# Quotes Crawler

A Python web crawler built with [Crawlee](https://crawlee.dev/python/) to scrape quotes from [quotes.toscrape.com](https://quotes.toscrape.com).

## Features

- Scrapes quote text, author names, and tags
- Handles pagination automatically
- Saves data to JSON file
- Prints quotes to console in real-time

## Installation

1. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Linux/Mac
# or
venv\Scripts\activate  # On Windows
```

2. Install dependencies:
```bash
pip install 'crawlee[all]'
pip install 'pydantic<2.10'  # Required for compatibility
```

## Usage

Run the crawler:
```bash
python main.py
```

The crawler will:
- Scrape all quotes from quotes.toscrape.com
- Print each quote, author, and tags to the console
- Save all data to `quotes.json`

## Output

The `quotes.json` file contains an array of quote objects:
```json
[
  {
    "text": "Quote text here",
    "author": "Author Name",
    "tags": ["tag1", "tag2", "tag3"]
  }
]
```

## Project Structure

```
.
├── main.py           # Main crawler script
├── requirements.txt  # Python dependencies
├── quotes.json      # Output file (generated)
└── README.md        # This file
```
