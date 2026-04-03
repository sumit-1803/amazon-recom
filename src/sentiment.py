import logging
import torch
import numpy as np
from transformers import AutoTokenizer, AutoModelForSequenceClassification
from scipy.special import softmax
from .utils import clean_text

logger = logging.getLogger(__name__)

class SentimentAnalyzer:
    def __init__(self, model_name="cardiffnlp/twitter-roberta-base-sentiment"):
        logger.info(f"Loading sentiment model: {model_name}")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_name)
        self.model.eval()

    def analyze_sentiment(self, text):
        """Analyzes sentiment of a single text string."""
        try:
            text = clean_text(text)
            if not text:
                return np.array([0.0, 0.0, 0.0])  # [negative, neutral, positive]
            
            inputs = self.tokenizer(text, return_tensors='pt', truncation=True, max_length=512)
            with torch.no_grad():
                outputs = self.model(**inputs)
            
            scores = outputs[0][0].detach().numpy()
            return softmax(scores)
        except Exception as e:
            logger.error(f"Error during sentiment analysis: {str(e)}")
            return np.array([0.0, 0.0, 0.0])

    def get_average_sentiment(self, reviews):
        """Computes average sentiment across a list of reviews."""
        if not reviews:
            logger.warning("No reviews to analyze.")
            return np.array([0.0, 0.0, 0.0])
        
        logger.info(f"Analyzing {len(reviews)} reviews...")
        total_scores = np.zeros(3)
        count = 0
        
        for review in reviews:
            score = self.analyze_sentiment(review)
            total_scores += score
            count += 1
        
        if count > 0:
            avg_score = total_scores / count
            logger.info(f"Average sentiment: Neg={avg_score[0]:.2f}, Neu={avg_score[1]:.2f}, Pos={avg_score[2]:.2f}")
            return avg_score
        
        return np.array([0.0, 0.0, 0.0])
