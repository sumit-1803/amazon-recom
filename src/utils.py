import logging
import re

def setup_logging():
    """Sets up basic logging configuration."""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("outputs/pipeline.log"),
            logging.StreamHandler()
        ]
    )

def remove_surrogates(text):
    """Removes UTF-16 surrogates from text for safe processing."""
    if not isinstance(text, str):
        return ""
    return text.encode('utf-16', 'surrogatepass').decode('utf-16')

def parse_price(price_str):
    """Parses Indian Rupee price string to integer."""
    try:
        # Remove currency symbol, commas and whitespace
        clean_price = re.sub(r'[^\d]', '', price_str)
        return int(clean_price) if clean_price else 0
    except (ValueError, TypeError):
        return 0

def parse_rating(rating_str):
    """Parses Amazon rating string (e.g., '4.5 out of 5 stars') to float."""
    try:
        if not rating_str or "No rating" in rating_str:
            return 0.0
        return float(rating_str.split()[0])
    except (ValueError, IndexError, AttributeError):
        return 0.0

def clean_text(text):
    """General text cleaning for sentiment analysis."""
    text = remove_surrogates(text)
    text = text.strip()
    return text
