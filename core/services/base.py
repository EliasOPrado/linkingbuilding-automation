# services/base.py

from abc import ABC, abstractmethod

class BaseScraper(ABC):

    def __init__(self, source):
        self.source = source

    @abstractmethod
    def fetch(self):
        pass

    @abstractmethod
    def parse(self, html):
        pass

    def run(self):
        html = self.fetch()
        return self.parse(html)