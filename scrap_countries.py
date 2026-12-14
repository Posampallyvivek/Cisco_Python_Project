#use butifulsoup for scraping countries


from bs4 import BeautifulSoup
import requests

url = "https://www.scrapethissite.com/pages/simple/"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")

countries = []
# extract country name, country capital, country population and area create list inside that tuple 
div_info = soup.find_all('div', class_="col-md-4")
for row in div_info:
    # extract country name, capital, population, and area
    country_name = row.select_one("h3.country-name").text if row.select_one("h3.country-name") else ""
    country_capital = row.select_one("span.country-capital").text if row.select_one("span.country-capital") else ""
    country_population = row.select_one("span.country-population").text if row.select_one("span.country-population") else ""
    country_area = row.select_one("span.country-area").text if row.select_one("span.country-area") else ""
    countries.append((country_name.strip(), country_capital, int(country_population), float(country_area)))
# format the output nicely





    

