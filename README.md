# Books to Scrape — Python Web Scraper

A Python web scraping project developed during my Codveda Data Science internship. It collects book information from the educational [Books to Scrape](https://books.toscrape.com/) website and exports structured records for further analysis.

## Project Goal

Build a repeatable workflow for retrieving paginated book listings and preparing them as tabular data.

## Features

- Traverse the website's 50 listing pages.
- Extract book titles, prices, ratings, and availability.
- Convert extracted records into structured tabular data.
- Export records to CSV and JSON.

The project is designed around the website's 1,000-book practice catalogue.

## Technology

- Python
- Requests
- BeautifulSoup
- Pandas

## Repository Contents

```text
.
├── main.py
├── notebooks/
├── data/
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting Started

**Requirements:** Python 3 and pip.

Clone the repository:

```bash
git clone https://github.com/Slimjoey56/Completed-Codveda-Task-1---Web-Scraping.git
cd Completed-Codveda-Task-1---Web-Scraping
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Review `main.py` for the script entry point, or open the notebook in `notebooks/` to follow the interactive workflow.

## Outputs

The `data/` directory contains the project's structured output files. Review the script or notebook for the exact file paths and export logic.

## Notes

This project uses a site created for web scraping practice. For other websites, follow their access policies and use reasonable request rates.

## Author

Jehosaphat Brobbey Impiani  
[GitHub](https://github.com/Slimjoey56)