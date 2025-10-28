"""Main entry point for Reddit AI Search Crawler."""
import sys

from src.search_engine import RedditSearchEngine


def run_interactive_mode(search_engine: RedditSearchEngine) -> None:
    """Run the search system in interactive mode.

    Args:
        search_engine: Initialized search engine instance
    """
    print("\n" + "=" * 80)
    print("REDDIT AI SEARCH - Interactive Mode")
    print("=" * 80)
    print("\nAsk me anything, and I'll search Reddit for relevant discussions!")
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        try:
            query = input("\nYour question: ").strip()

            if query.lower() in ['quit', 'exit', 'q']:
                print("\nGoodbye!")
                break

            if not query:
                print("Please enter a question.")
                continue

            answer = search_engine.search(query)

            print("\n" + "=" * 80)
            print("ANSWER")
            print("=" * 80)
            print(f"\n{answer}\n")

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again with a different query.")


def run_single_query(search_engine: RedditSearchEngine, query: str) -> None:
    """Run a single query.

    Args:
        search_engine: Initialized search engine instance
        query: The search query
    """
    answer = search_engine.search(query)

    print("\n" + "=" * 80)
    print("ANSWER")
    print("=" * 80)
    print(f"\n{answer}\n")


def main():
    """Main function to run the Reddit AI search."""
    search_engine = RedditSearchEngine()

    # Check if query is provided as command line argument
    if len(sys.argv) > 1:
        # Single query mode
        query = ' '.join(sys.argv[1:])
        run_single_query(search_engine, query)
    else:
        # Interactive mode
        run_interactive_mode(search_engine)


if __name__ == '__main__':
    main()
