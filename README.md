# SEO Analyzer

A python script that scrapes the HTML of a webpage to check for the pressence of titles, headings, etc.

# Features
- Checks for page title, meta description, headings (h1-h3), image alt text
- Extracts top 10 most use words on the webpage
- Saves the results in an excel file with sheets for Good, Bad, and Keywords

# Requirements
- Pandas
- BeautifulSoup4
- requests
- nltk
- openpyxl

# Usage
seo_analysis("https://example.com")

