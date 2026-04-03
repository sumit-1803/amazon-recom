import logging
import json
import os
from .utils import parse_price, parse_rating

logger = logging.getLogger(__name__)

class Recommender:
    def __init__(self, weight_rating=0.4, weight_price=0.2, weight_sentiment=0.4):
        self.w_rating = weight_rating
        self.w_price = weight_price
        self.w_sentiment = weight_sentiment

    def rank_products(self, products_data):
        """Ranks products based on a hybrid score of Rating, Price, and Sentiment."""
        if not products_data:
            logger.warning("No product data to rank.")
            return []

        logger.info(f"Ranking {len(products_data)} products...")
        
        # Extract numerical values for normalization
        prices = []
        for p in products_data:
            p['numeric_price'] = parse_price(p['price'])
            p['numeric_rating'] = parse_rating(p['rating'])
            prices.append(p['numeric_price'])
        
        min_price = min(prices) if prices else 0
        max_price = max(prices) if prices else 1
        price_range = max_price - min_price if max_price != min_price else 1

        ranked_results = []
        for p in products_data:
            # Normalize price (lower is better, so we subtract from 1 after normalization)
            norm_price = (p['numeric_price'] - min_price) / price_range
            
            # Sentiment score = (Positive - Negative)
            # p['sentiment'] is [neg, neu, pos]
            sentiment_array = p.get('sentiment', [0.0, 0.0, 0.0])
            sentiment_diff = sentiment_array[2] - sentiment_array[0]
            
            # Formula: 0.4 * Rating (scaled to 0-1) - 0.2 * NormalizedPrice + 0.4 * SentimentDifference
            # Rating is usually out of 5, so dividing by 5 to scale to 0-1
            rating_score = p['numeric_rating'] / 5.0
            
            score = (self.w_rating * rating_score) - (self.w_price * norm_price) + (self.w_sentiment * sentiment_diff)
            
            p['final_score'] = round(score, 4)
            ranked_results.append(p)

        # Sort by final score descending
        ranked_results.sort(key=lambda x: x['final_score'], reverse=True)
        
        logger.info("Ranking complete.")
        return ranked_results

    def save_results(self, ranked_results, output_path="outputs/results.json"):
        """Saves the ranked results to a JSON file."""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(ranked_results, f, indent=4, ensure_ascii=False)
        logger.info(f"Results saved to {output_path}")
