import logging
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
import time

logger = logging.getLogger(__name__)

# -------------------------------------------------------------------------
# MAINTENANCE NOTE:
# Amazon.in periodically updates its website HTML/CSS structure.
# If the scraper stops collecting products (0 results), the CSS selectors
# below likely need updating. Use `debug_selectors.py` in the project root
# to inspect the live DOM and find the correct selectors.
# Last verified: April 2026
# -------------------------------------------------------------------------


class AmazonScraper:
    def __init__(self, headless=False):
        options = webdriver.ChromeOptions()
        # Reduce automation detection signals
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        if headless:
            options.add_argument("--headless")
        self.driver = webdriver.Chrome(options=options)
        self.driver.maximize_window()

    def scrape_products(self, search_term, max_products=5, max_scroll_attempts=5):
        """
        Scrapes up to max_products from Amazon.in for the given search term.
        Stops after max_scroll_attempts scrolls to prevent infinite loops.
        """
        logger.info(f"Starting scrape for: '{search_term}' (target: {max_products} products)")
        products_data = []
        seen_titles = set()

        try:
            self.driver.get("https://www.amazon.in")
            time.sleep(2)

            search_box = WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.ID, "twotabsearchtextbox"))
            )
            search_box.clear()
            search_box.send_keys(search_term)
            search_box.send_keys(Keys.RETURN)

            WebDriverWait(self.driver, 15).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, "div.s-result-item"))
            )
            time.sleep(2)

            scroll_attempts = 0
            while len(products_data) < max_products and scroll_attempts < max_scroll_attempts:
                items = self.driver.find_elements(
                    By.CSS_SELECTOR,
                    "div.s-result-item[data-component-type='s-search-result']"
                )
                logger.info(f"Found {len(items)} items on page (scroll {scroll_attempts + 1}/{max_scroll_attempts})")

                new_found = 0
                for item in items:
                    if len(products_data) >= max_products:
                        break

                    try:
                        # --- Title: Amazon no longer wraps title in <a>, use h2 span ---
                        title_el = item.find_element(By.CSS_SELECTOR, "h2 span")
                        title = title_el.text.strip()

                        # --- Price ---
                        price_el = item.find_element(By.CSS_SELECTOR, "span.a-price-whole")
                        price = price_el.text.strip()

                        # --- URL: Construct from data-asin on the card ---
                        asin = item.get_attribute("data-asin")
                        if asin:
                            url = f"https://www.amazon.in/dp/{asin}"
                        else:
                            # Fallback: try any /dp/ link in the card
                            try:
                                url_el = item.find_element(By.CSS_SELECTOR, "a[href*='/dp/']")
                                url = url_el.get_attribute("href")
                            except NoSuchElementException:
                                url = ""

                        # Skip empty or duplicate products
                        if not title or not price or title in seen_titles:
                            continue

                        try:
                            rating_el = item.find_element(By.CSS_SELECTOR, "span.a-icon-alt")
                            rating = rating_el.get_attribute("textContent")
                        except NoSuchElementException:
                            rating = "No rating"

                        seen_titles.add(title)
                        products_data.append({
                            "title": title,
                            "price": price,
                            "rating": rating,
                            "url": url
                        })
                        new_found += 1
                        logger.info(f"  [+] Scraped: {title[:70]}...")

                    except NoSuchElementException:
                        continue

                if len(products_data) < max_products:
                    if new_found == 0:
                        # No new products on scroll - probably blocked or end of page
                        logger.warning("No new products found. Stopping scroll early.")
                        break
                    logger.info("Scrolling for more products...")
                    self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                    time.sleep(3)
                    scroll_attempts += 1

            logger.info(f"Scrape complete. Collected {len(products_data)} products.")
            return products_data

        except Exception as e:
            logger.error(f"Scraping failed: {str(e)}")
            return products_data

    def close(self):
        self.driver.quit()
