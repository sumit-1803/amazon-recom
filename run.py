import argparse
import logging
import json
import os
from src.utils import setup_logging
from src.scraper import AmazonScraper
from src.review_fetcher import ReviewFetcher
from src.sentiment import SentimentAnalyzer
from src.recommender import Recommender

def main():
    parser = argparse.ArgumentParser(description="Sentiment-Enhanced Amazon Product Recommender")
    parser.add_argument("--search", type=str, default="iphone 15", help="Product to search for on Amazon")
    parser.add_argument("--max-products", type=int, default=5, help="Maximum products to scrape")
    parser.add_argument("--max-reviews", type=int, default=10, help="Maximum reviews to fetch per product")
    parser.add_argument("--headless", action="store_true", help="Run browser in headless mode")
    args = parser.parse_args()

    # Ensure output directory exists
    os.makedirs("outputs", exist_ok=True)
    setup_logging()
    logger = logging.getLogger("Main")

    logger.info("Starting Recommendation Pipeline...")

    # 1. Scrape Products
    scraper = AmazonScraper(headless=args.headless)
    try:
        products = scraper.scrape_products(args.search, max_products=args.max_products)
    finally:
        scraper.close()

    if not products:
        logger.error("No products found. Exiting.")
        return

    # 2. Fetch Reviews
    fetcher = ReviewFetcher(headless=args.headless)
    try:
        for p in products:
            p['reviews'] = fetcher.fetch_reviews(p['url'], max_reviews=args.max_reviews)
    finally:
        fetcher.close()

    # 3. Sentiment Analysis
    analyzer = SentimentAnalyzer()
    for p in products:
        p['sentiment'] = analyzer.get_average_sentiment(p['reviews']).tolist()

    # 4. Rank Products
    recommender = Recommender()
    ranked_results = recommender.rank_products(products)

    # 5. Output Results
    recommender.save_results(ranked_results)

    print("\n" + "="*50)
    print("TOP PRODUCTS RANKED BY SENTIMENT & VALUE")
    print("="*50)
    for i, p in enumerate(ranked_results, 1):
        print(f"{i}. {p['title']}")
        print(f"   Price: ₹{p['price']} | Rating: {p['rating']}")
        print(f"   Sentiment Score (Pos-Neg): {p['final_score']}")
        print(f"   URL: {p['url']}")
        print("-" * 50)

    if ranked_results:
        best = ranked_results[0]
        print(f"\n🏆 BEST PRODUCT: {best['title']}")
        print(f"   Final Recommendation Score: {best['final_score']}")
    
    print("\nFull results saved to 'outputs/results.json'")
    print("Pipeline Log saved to 'outputs/pipeline.log'")

if __name__ == "__main__":
    main()
