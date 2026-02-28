# services/medium.py

import requests
from bs4 import BeautifulSoup
from .base import BaseScraper

class MediumScraper(BaseScraper):

    def fetch(self):
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(self.source.url, headers=headers)
        return response.text

    def parse(self, html):
        soup = BeautifulSoup(html, "html.parser")
        prospects = []

        for article in soup.find_all("a", href=True):
            href = article["href"]
            if "medium.com" in href:
                prospects.append(("medium.com", href))

        return prospects