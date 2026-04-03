# Sentiment-Enhanced Recommender System for E-Commerce 

[![Status](https://img.shields.io/badge/status-research--project-success.svg)]()
[![Python](https://img.shields.io/badge/python-3.8%2B-blue.svg)]()
[![NLP](https://img.shields.io/badge/NLP-RoBERTa-orange.svg)]()


📄 Research Paper: [[Google Drive / PDF Link]](https://drive.google.com/file/d/1BOw8_iPX_Tc5c6A-Zs7aTUczu46QpDi6/view?usp=sharing)
---

##  Overview

This project presents a **hybrid recommender system** that integrates traditional recommendation signals (price and rating) with **Natural Language Processing (NLP)-based sentiment analysis** to improve the reliability of product recommendations.

Conventional recommender systems often rely heavily on numerical ratings, which can be biased or lack contextual depth. This work addresses that limitation by incorporating **semantic understanding of user-generated reviews** using a pretrained transformer model.

This implementation is based on my undergraduate research work on:

> *Sentiment-Enhanced Recommender Systems using Hybrid Deep Learning Models*

---

##  Problem Statement

In large-scale e-commerce platforms, users frequently encounter **information overload** and inconsistent product signals:

* High ratings may not reflect actual user satisfaction
* Reviews often contain nuanced feedback not captured numerically
* Price-value trade-offs are not explicitly modeled

### Objective

To design a system that:

* Extracts real-world product and review data
* Performs sentiment analysis on textual feedback
* Combines structured and unstructured signals into a unified ranking score

---

##  Methodology
The system follows a **hybrid recommendation approach**:

1. **Data Acquisition**

   * Product metadata and reviews are scraped from Amazon using Selenium

2. **Text Processing & Sentiment Analysis**

   * Reviews are preprocessed and analyzed using:

     * `cardiffnlp/twitter-roberta-base-sentiment`
   * Sentiment scores are computed for each review
   * Final sentiment is calculated as the **average sentiment across all reviews**

3. **Hybrid Scoring Model**

The final recommendation score is computed as:

[
Score = 0.4 \cdot Rating_{norm} - 0.2 \cdot Price_{norm} + 0.4 \cdot Sentiment_{diff}
]

Where:

* `Rating_norm`: Normalized product rating
* `Price_norm`: Normalized price (penalized)
* `Sentiment_diff`: Difference between positive and negative sentiment probabilities

---

##  System Architecture

The project follows a modular and reproducible design:

```
project-root/
│
├── run.py                 # Main pipeline (entry point)
├── src/
│   ├── scraper.py         # Product scraping module
│   ├── review_fetcher.py  # Review extraction module
│   ├── sentiment.py       # Transformer-based sentiment analysis
│   ├── recommender.py     # Hybrid ranking engine
│   └── utils.py           # Helper functions
│
├── data/                  # Sample datasets for reproducibility
├── outputs/               # Results and logs
└── notebooks/             # Exploratory analysis
```

---

##  Tech Stack

* **Language**: Python 3.8+
* **NLP Framework**: Hugging Face Transformers
* **Model**: RoBERTa (Twitter sentiment pretrained)
* **Web Scraping**: Selenium WebDriver
* **Numerical Computation**: NumPy, SciPy
* **Data Handling**: JSON

---

##  How to Run

> **⚠️ Scraper Compatibility Notice**
> This project uses Selenium to scrape live data from Amazon.in. Amazon frequently updates its website structure (HTML/CSS), which may cause the scraper to stop working without code changes.
> If scraping fails, check `src/scraper.py` and update the CSS selectors to match Amazon's current DOM.
> The core NLP and ranking logic (`src/sentiment.py`, `src/recommender.py`) remain unaffected by this and can be tested independently using the sample data in `data/`.

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Execute the Pipeline

```bash
python run.py --search "smartphone" --max-products 5
```

### 3. Output

* Ranked product list in terminal
* JSON output stored in:

```
outputs/results.json
```

---

##  Sample Output

| Product Name | Rating | Price   | Sentiment Score | Rank   |
| ------------ | ------ | ------- | --------------- | ------ |
| iPhone 15    | 4.6    | ₹71,000 | +0.82           | **#1** |
| Samsung S23  | 4.5    | ₹65,000 | +0.78           | #2     |

---

##  Key Contributions

* Integration of **NLP-based sentiment signals** into recommendation systems
* Implementation of a **hybrid scoring function** combining structured and unstructured data
* End-to-end pipeline from **data acquisition → NLP → ranking**
* Focus on **real-world applicability and reproducibility**

---

##  Future Work

* Aspect-based sentiment analysis (battery, camera, performance)
* Integration with collaborative filtering techniques
* Multilingual sentiment modeling
* Incorporation of temporal price trends

---

##  Notes for Evaluation

* This project demonstrates:

  * Applied Natural Language Processing
  * System design and modular architecture
  * Practical implementation of research concepts

* A detailed research explanation is available in the accompanying paper.

* **Note on Web Scraping**: The data acquisition layer (`src/scraper.py`, `src/review_fetcher.py`) relies on Selenium and Amazon's HTML structure, which changes periodically. The scraper reflects the DOM structure as of **April 2026**. If evaluated at a later date, minor selector updates may be required. The NLP and recommendation logic is fully independent and can be verified using the sample datasets in `data/`.

---

##  Author

**Sumit Kumar**
Bachelor of Technology in Computer Science and Engineering

---

