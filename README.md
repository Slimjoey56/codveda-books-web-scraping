# Books to Scrape: Web Scraping, Cleaning and EDA Pipeline

**A Python pipeline that scrapes all 1,000 books from a 50-page online catalogue, cleans and normalises the data, and analyses prices and ratings. Built during my Data Science internship with Codveda.**

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-4B8BBE)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)

## Internship tasks

| Task | What I built | Where |
|---|---|---|
| 1. Web scraping | Scraper that goes through all 50 pages of [books.toscrape.com](https://books.toscrape.com) and extracts title, price, availability and star rating | [`main.py`](main.py), [`notebooks/Task_1_Web_Scraping.ipynb`](notebooks/Task_1_Web_Scraping.ipynb) |
| 2. Data cleaning | Converted price text to numbers, mapped star ratings to 1–5, checked for missing values and duplicates, min–max normalised prices | [`notebooks/Task_2_Data_Cleaning_Preprocessing.ipynb`](notebooks/Task_2_Data_Cleaning_Preprocessing.ipynb) |
| 3. Exploratory analysis | Distributions, outlier check, rating counts and price–rating correlation | [`notebooks/Task_3_Exploratory_Data_Analysis.ipynb`](notebooks/Task_3_Exploratory_Data_Analysis.ipynb) |

## Findings

- **1,000 books** scraped, with no missing values or duplicates.
- Prices range from **£10.00 to £59.99** (median £35.98) and are spread fairly evenly across that range, with no extreme outliers.
- Ratings are spread across all five star levels (179–226 books each).
- **Price and rating are unrelated** (r ≈ 0.03): more expensive books don't get better ratings.

<p align="center">
  <img src="images/price_distribution.png" width="49%" alt="Price distribution">
  <img src="images/price_vs_rating.png" width="49%" alt="Price vs rating">
</p>

## Run the scraper

```bash
git clone https://github.com/Slimjoey56/Completed-Codveda-Task-1---Web-Scraping.git
cd Completed-Codveda-Task-1---Web-Scraping
pip install -r requirements.txt

python main.py             # all 50 pages, about 30 seconds
python main.py --pages 3   # quick test run
python -m unittest -v      # tests for parsing and cleaning
```

The scraper uses one session, a timeout on every request and a short pause between pages, so it doesn't overload the site. It writes:

| File | Contents |
|---|---|
| `data/books.csv`, `data/books.json` | Raw scraped records |
| `data/cleaned_books.csv` | Numeric prices, ratings from 1 to 5, and a normalised price column |

## Project structure

```text
.
├── main.py          # scrape → clean → export pipeline
├── test_main.py     # unit tests using a saved HTML sample
├── notebooks/       # tasks 1–3, step by step
├── data/            # scraped and cleaned datasets
└── images/          # charts used in this README
```

## Author

**Jehosaphat Brobbey Impiani**
[GitHub](https://github.com/Slimjoey56) · [LinkedIn](https://www.linkedin.com/in/jehosaphat-brobbey-impiani-9797b8252/)
