#here we will be writing code for all the tools used for this project
from langchain.tools import tool 
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient #used to create web search tool
#we can create tavily as custom tool if we import directly from tavily
#we could use tavily be importing it from langchain
from rich import print
from bs4 import BeautifulSoup #library for web scraping
from readability import Document
import trafilatura #this we need for beautiful soup
import re 
#important: to test our code here we can do it in main.py and then transfer to endpoint app.py

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool #invoke this funwhen we read commented scripts in main.py to check if our tool was working this decorator was not used
#this decorator is now used to ction - see code for how its done in main.py
def web_search(query : str) -> str:
    """Search the web for recent and reliable information on a topic . Returns Titles , URLs and snippets."""
    results = tavily.search(query=query,max_results=5) #we specify to return 5 query results

    #print(results) #this print is from rich library it gives cleaner output

# we can test this in main.py with following code:
#from src.tools.tools import web_search #this will import this websearch tool we created
#web_search("Latest news on use of agents in AI")
#Notes: I got an error when trying to run main.py, it said it coudnt' find module and not run
#src. I reinstalled requirements in the root directory, need to know why after this command
#python main.py in terminal still did not run since main.py was in src - had to move it root
#directory for it to work.

#after executing main.py with the print(results) line, we were able to get url, content etc
#so we can get what we need so print(results) was commented and following code executed
    out = []

    for r in results['results']: #in results we have title, url content and we append to out list
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    
    return "\n----\n".join(out)

#Following code was generated using chatgpt to get a tool that scrapes the web from the url provided

@tool #invoke this funwhen we read commented scripts in main.py to check if our tool was working this decorator was not used
#this decorator is now used to ction - see code for how its done in main.py

def scrape_url(url: str) -> str:
    """
    Scrape and extract clean readable content from a URL.
    Uses multiple extraction strategies for better reliability.
    """

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0 Safari/537.36"
        ),
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
    }

    try:
        # ── Fetch page ─────────────────────────────────────
        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        html = response.text

        # ──────────────────────────────────────────────────
        # Strategy 1 → trafilatura (BEST for articles/blogs)
        # ──────────────────────────────────────────────────
        extracted = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=False
        )

        if extracted and len(extracted.strip()) > 200:
            cleaned = re.sub(r'\s+', ' ', extracted)
            return cleaned[:5000]

        # ──────────────────────────────────────────────────
        # Strategy 2 → readability
        # ──────────────────────────────────────────────────
        doc = Document(html)
        clean_html = doc.summary()

        soup = BeautifulSoup(clean_html, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        if text and len(text.strip()) > 200:
            cleaned = re.sub(r'\s+', ' ', text)
            return cleaned[:5000]

        # ──────────────────────────────────────────────────
        # Strategy 3 → fallback full page extraction
        # ──────────────────────────────────────────────────
        soup = BeautifulSoup(html, "html.parser")

        for tag in soup([
            "script",
            "style",
            "nav",
            "footer",
            "header",
            "aside",
            "form"
        ]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        cleaned = re.sub(r'\s+', ' ', text)

        if cleaned:
            return cleaned[:5000]

        return "Could not extract meaningful content from the page."

    except requests.exceptions.Timeout:
        return "Request timed out while scraping the URL."

    except requests.exceptions.HTTPError as e:
        return f"HTTP error occurred: {str(e)}"

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
