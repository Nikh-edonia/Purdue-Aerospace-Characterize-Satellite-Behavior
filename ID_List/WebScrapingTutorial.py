#https://www.geeksforgeeks.org/python/python-web-scraping-tutorial/

"""
import requests #pip install requests via terminal

res = requests.get("https://www.geeksforgeeks.org/python/python-programming-language-tutorial/")
print(res.status_code) #Returns HTML status code, 200 = success
print(res.content) #Returns raw HTML in bytes
"""

#Parsing w/ BeautifulSoup: pip install beautifulsoup4

"""
import requests
from bs4 import BeautifulSoup

res = requests.get("https://www.geeksforgeeks.org/python/python-programming-language-tutorial")
soup = BeautifulSoup(res.content, "html.parser") 
    #Converts html insto searchable object
    #BeautifulSoup(html, parser)
print(soup.prettify())
    #Formats for reading

"""

#Now we want to extract specific content. Example: all <p>
"""
import requests
from bs4 import BeautifulSoup

#Fetch and parse the page
res = requests.get("https://www.geeksforgeeks.org/python/python-programming-language-tutorial")
soup = BeautifulSoup(res.content, 'html.parser')

#Find the main content driver
content = soup.find("div", class_="article--viewer_content")
if content:
    for para in content.find_all('p'):
        print(para.text.strip())
else:
    print("No article content found.")

"""
#Selenium - pip install selenium (Goes into terminal)
    # Web driver = Selenium's translator btwn python, web page (ChromeDriver/GeckoDriver/EdgeDriver)
    # Open browser, load, extract, simulate clicks, etc.
"""
from selenium import webdriver
driver = webdriver.Firefox()
driver.get("https://www.google.co.in/search?q=geeksforgeeks")

#Separate example is provided, however, I will not be downloading GeckoDriver rn
#This is supposed to open a separate the webpage in Firefox
"""
"""
from lxml import html
import requests

url = "https://www.rice.edu"
res = requests.get(url)
doc = html.fromstring(res.content) # Converts HTML content into tree-like structure
print("Status Code:", res.status_code)

#Extract text links
links = doc.xpath("//a/text()") # Use XPath expressions to extract specific HTML elements 
for t in links:
    print(t)

#Find a way to make this give you a link to open
"""
"""
import urllib.request
url = 'https://www.example.com/'
try:
    res = urllib.request.urlopen(url) #Opens webpage, returns response object
    data = res.read()   #Reads raw HTML data in bytes
    html = data.decode('utf-8') #Converts bytes into readable string
    print(html) #Displays webpage HTML content
except Exception as e:
    print("Error fetching URL:", e)
"""

"""
import pyautogui

pyautogui.moveTo(519,1060,duration=2)
pyautogui.click()

pyautogui.moveTo(1717, 352, duration=1)
pyautogui.click()

"""
"""
import schedule
import time

def func():
    print("GeeksForGeek")

schedule.every(1).minutes.do(func) #Schedules func to run every 1 minute

while True:
    schedule.run_pending() #Checks if any job is due then runs it
    time.sleep(1) #Prevents CPU waste from running continuously
    """