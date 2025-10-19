import asyncio
import json
from crawlee.crawlers import BeautifulSoupCrawler, BeautifulSoupCrawlingContext


async def main() -> None:
    """Main function to run the crawler."""

    # List to store all scraped quotes
    quotes_data = []

    # Create the crawler instance
    crawler = BeautifulSoupCrawler(
        max_requests_per_crawl=50,  # Limit requests to avoid overloading
    )

    # Define the default request handler
    @crawler.router.default_handler
    async def request_handler(context: BeautifulSoupCrawlingContext) -> None:
        """Handle each request and extract quote data."""
        context.log.info(f'Processing {context.request.url}...')

        # Extract all quotes from the current page
        quotes = context.soup.select('div.quote')

        for quote in quotes:
            # Extract quote text
            text = quote.select_one('span.text').get_text(strip=True)

            # Extract author name
            author = quote.select_one('small.author').get_text(strip=True)

            # Extract tags
            tags = [tag.get_text(strip=True) for tag in quote.select('div.tags a.tag')]

            # Store the quote data
            quote_data = {
                'text': text,
                'author': author,
                'tags': tags
            }
            quotes_data.append(quote_data)

            # Print the quote
            print(f"\nQuote: {text}")
            print(f"Author: {author}")
            print(f"Tags: {', '.join(tags)}")

        # Find and enqueue pagination links
        next_page = context.soup.select_one('li.next a')
        if next_page:
            from urllib.parse import urljoin
            next_url = urljoin(str(context.request.loaded_url), next_page['href'])
            await context.add_requests([next_url])

    # Run the crawler with the starting URL
    await crawler.run(['https://quotes.toscrape.com'])

    # Save all quotes to a JSON file
    with open('quotes.json', 'w', encoding='utf-8') as f:
        json.dump(quotes_data, f, indent=2, ensure_ascii=False)

    print(f"\n\nTotal quotes scraped: {len(quotes_data)}")
    print("Data saved to quotes.json")


if __name__ == '__main__':
    asyncio.run(main())
