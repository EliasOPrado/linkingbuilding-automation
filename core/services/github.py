import logging
import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse
from .base import BaseScraper


class GithubScraper(BaseScraper):

    EXCLUDED_DOMAINS = {
        "github.com",
        "www.github.com",
        "docs.github.com",
        "twitter.com",
        "linkedin.com",
        "facebook.com",
        "instagram.com",
    }

    def fetch(self):
        logging.info("Start fetching data for Github.")

        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        }

        try:
            response = requests.get(self.source.url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.text

        except requests.RequestException as e:
            logging.error(f"Error fetching {self.source.url}: {e}")
            return ""

    def parse(self, html):
        if not html:
            return []

        soup = BeautifulSoup(html, "html.parser")
        links = set()

        for a in soup.find_all("a", href=True):
            href = a["href"]

            # Only absolute URLs
            if not href.startswith("http"):
                continue

            parsed = urlparse(href)
            domain = parsed.netloc.lower()

            # Remove www.
            if domain.startswith("www."):
                domain = domain.replace("www.", "")

            # Skip unwanted domains
            if domain in self.EXCLUDED_DOMAINS:
                continue

            # Skip GitHub internal links
            if "github.com" in domain:
                continue

            links.add((domain, href))

        logging.info(f"Extracted {len(links)} external links.")

        return list(links)