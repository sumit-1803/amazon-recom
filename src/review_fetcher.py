import logging
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException

logger = logging.getLogger(__name__)

class ReviewFetcher:
    def __init__(self, headless=False):
        options = webdriver.ChromeOptions()
        if headless:
            options.add_argument("--headless")
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()

    def fetch_reviews(self, product_url, max_reviews=10):
        """Fetches customer reviews for a given product URL."""
        logger.info(f"Fetching reviews for product: {product_url}")
        reviews = []
        
        try:
            self.driver.get(product_url)
            time.sleep(5)  # Wait for dynamic content
            
            # Scroll to reviews section
            element_xpath = '//*[@id="cm-cr-dp-review-list"]'
            try:
                review_list_el = self.driver.find_element(By.XPATH, element_xpath)
                self.driver.execute_script("arguments[0].scrollIntoView();", review_list_el)
            except NoSuchElementException:
                logger.warning(f"Review list container not found for {product_url}")
                return reviews

            WebDriverWait(self.driver, 10).until(
                EC.presence_of_element_located((By.ID, "cm-cr-dp-review-list"))
            )
            
            review_elements = self.driver.find_elements(By.XPATH, './/div[starts-with(@id, "customer_review-")]')
            
            for i, review_el in enumerate(review_elements[:max_reviews], 1):
                try:
                    review_id = review_el.get_attribute('id')
                    # Review text can be in different spans depending on the page layout
                    # Trying to find the common div containing the review body
                    review_text_el = review_el.find_element(By.CSS_SELECTOR, "span[data-hook='review-body']")
                    review_text = review_text_el.text.strip()
                    
                    if review_text:
                        reviews.append(review_text)
                        logger.info(f"Fetched review {i}")
                except (NoSuchElementException, Exception) as e:
                    logger.warning(f"Error fetching review {i}: {str(e)}")
            
            return reviews

        except Exception as e:
            logger.error(f"Error fetching reviews for {product_url}: {str(e)}")
            return reviews

    def close(self):
        self.driver.quit()
