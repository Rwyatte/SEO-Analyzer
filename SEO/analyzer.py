# Warnings, Title, Meta Description, Headings, Image Alt, Keywords
from bs4 import BeautifulSoup
import pandas as pd
import requests
import nltk
from nltk.tokenize import word_tokenize
nltk.download('stopwords')
nltk.download('punkt_tab')

def seo_analysis(url):
    #Send a request to get the URL content
    res = requests.get(url).text

    #parse the html of the url content
    soup = BeautifulSoup(res, "html.parser")

    #Lists to store words
    good, bad = [], []

    #title
    title = soup.find("title").text
    if title:
        good.append(f"Title Exists: {title}")
    else:
        bad.append(f"No Title")

    #Meta Description
    meta_d = soup.find('meta', attrs={'name': 'description'})
    if meta_d and meta_d.get('content'):
        good.append(f"Meta Description Exists: {meta_d}")
    else:
        bad.append("No Meta Description")


    #Headings
    headings = ['h1', 'h2', 'h3']
    h_tags = []
    for headings in soup.find_all(headings):
        good.append(f"{headings.name} --> {headings.text.strip()}")
        h_tags.append(headings.name)

    if 'h1' not in h_tags:
        bad.append("No h1 found")


    #Image Alt
    for i in soup.find_all('img'):
        alt_text = i.get("alt")
        if not alt_text:
            bad.append("No alt text found")
        else:
            good.append(f"Alt text found: {alt_text.strip()}")

    #Grab the keywords
    bod = soup.find('body').text
    words = [i.lower() for i in word_tokenize(bod)]
    sw = nltk.corpus.stopwords.words('english')

    new_words = []
    for i in words:
        if i not in sw and i.isalpha():
            new_words.append(i)

    freq = nltk.FreqDist(new_words)

    #Data Frame creation
    good_df = pd.DataFrame(good, columns=["The Good"])
    bad_df = pd.DataFrame(bad, columns=["The Bad"])
    keywords_df = pd.DataFrame(freq.most_common(10), columns=["Keywords", "Frequency"])

    #Write to Excel File
    with pd.ExcelWriter("seo_analysis.xlsx", engine="openpyxl") as writer:
        good_df.to_excel(writer, sheet_name="Good", index=False)
        bad_df.to_excel(writer, sheet_name="Bad", index=False)
        keywords_df.to_excel(writer, sheet_name="Keywords", index=False)

    #Print conformation
    print(f"Analysis for {url} saved to 'seo_analysis.xlsx' ")

    

#Insert URL of website to use
seo_analysis("") 