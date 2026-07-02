\# Books Web Scraper



\## Overview

This project is a Python web scraper that extracts book information from the "Books to Scrape" website. The scraped data is exported to an Excel file for further analysis.



\## Features

\- Scrapes book titles, prices.

\- Handles HTTP request errors using `try-except`.

\- Parses HTML using BeautifulSoup.

\- Exports the scraped data to an Excel file using Pandas.



\## Technologies Used

\- Python

\- Requests

\- BeautifulSoup4

\- Pandas

\- OpenPyXL



\## Project Structure



```

Books\_Web\_Scraper/

│── Books\_Scraper.py

│── Books\_Scraping.xlsx

│── README.md

│── requirements.txt

│── .gitignore

└── Screenshots/

&#x20;   └── output.png

```



\## Installation



1\. Clone the repository



```bash

git clone https://github.com/fizajaleel03/books-web-scraper.git

```



2\. Navigate to the project



```bash

cd books-web-scraper

```



3\. Install dependencies



```bash

pip install -r requirements.txt

```



4\. Run the scraper



```bash

python Books\_Scraper.py

```



\## Output



The scraper generates:



```

Books\_Scraping.xlsx

```



containing:



\- Book Title

\- Price



\## Screenshot



!\[Sample Output](Screenshots/output.png)



\## Author



Fiza Jaleel

