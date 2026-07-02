# Books Web Scraper

## Overview

This project is a Python web scraper that extracts book titles and prices from the **Books to Scrape** website. The scraped data is exported to an Excel file for further analysis.

## Features

- Scrapes book titles and prices.
- Handles HTTP request errors using `try-except`.
- Parses HTML using BeautifulSoup.
- Exports the scraped data to an Excel file using Pandas.

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- Pandas
- OpenPyXL

## Project Structure

```text
Books_Web_Scraper/
│── Books_Scraper.py
│── Books_Scraping.xlsx
│── README.md
│── requirements.txt
│── .gitignore
└── Screenshots/
    └── output.png
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/fizajaleel03/books-web-scraper.git
```

### 2. Navigate to the project folder

```bash
cd books-web-scraper
```

### 3. Install the required libraries

```bash
pip install -r requirements.txt
```

### 4. Run the scraper

```bash
python Books_Scraper.py
```

## Output

The scraper generates an Excel file named:

`Books_Scraping.xlsx`

containing the following columns:

- Book Title
- Price

## Screenshot

![Sample Output](Screenshots/output.png)

## Author

**Fiza Jaleel**