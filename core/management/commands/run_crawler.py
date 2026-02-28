# management/commands/run_crawler.py
import logging
from django.core.management.base import BaseCommand
from core.models import Source, Prospect
from core.services.factory import get_scraper

class Command(BaseCommand):

    def handle(self, *args, **kwargs):
        logging.info(" Start crawling all the links from the page with prospects.")
        sources = Source.objects.filter(active=True)

        for source in sources:
            scraper = get_scraper(source)
            results = scraper.run()

            for domain, url in results:
                Prospect.objects.get_or_create(
                    source=source,
                    domain=domain,
                    defaults={
                        "url": url
                    }
                )

        self.stdout.write(self.style.SUCCESS("Crawling completed"))