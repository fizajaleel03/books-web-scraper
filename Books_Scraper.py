import requests
from bs4 import BeautifulSoup
import pandas as pd
from time import sleep

data={
    "Book Title": [],
    "Book Price": []
}

def has_title(tag):
    return tag.has_attr("title")

for i in range(1,51):
    url=f"https://books.toscrape.com/catalogue/page-{i}.html"
    try:
        res=requests.get(url)
        res.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch page {i}: {e}")
        continue

    soup=BeautifulSoup(res.content, "html.parser")

    #For Book's Names:

    s=soup.find_all(has_title)
    for book_name in s:
        print(book_name.get("title"))
        data["Book Title"].append(book_name.get("title"))

    #For Book's Prices:

    price=soup.select("p.price_color")
    for prices in price:
        if prices:
            print(prices.get_text())
        else:
            print("Price N/A")
        data["Book Price"].append(prices.get_text())

    sleep(1)


# print(soup.prettify())


#For Saving in Excel File
df=pd.DataFrame(data)
try:
    df.to_excel("Books_Pagin_ation.xlsx", index=False)
except Exception as ex:
    print("Could not save file", e)

