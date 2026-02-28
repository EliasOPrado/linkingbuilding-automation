# services/factory.py

from .github import GithubScraper
from .medium import MediumScraper

def get_scraper(source):

    if source.source_type == "github":
        return GithubScraper(source)

    if source.source_type == "medium":
        return MediumScraper(source)

    raise ValueError("Unsupported source type")