from django.core.management.base import BaseCommand, CommandError

from engine.crawler import crawl, save_documents


class Command(BaseCommand):
    help = "Crawl a bounded set of DSA-related Wikipedia pages into SQLite."

    def add_arguments(self, parser):
        parser.add_argument("--max-pages", type=int, default=100)
        parser.add_argument("--reset", action="store_true")

    def handle(self, *args, **options):
        max_pages = options["max_pages"]
        if not 1 <= max_pages <= 2000:
            raise CommandError("--max-pages must be between 1 and 2000.")

        self.stdout.write(f"Crawling up to {max_pages} DSA pages...")
        documents = crawl(max_pages=max_pages)
        count = save_documents(documents, reset=options["reset"])
        self.stdout.write(self.style.SUCCESS(f"Saved {count} DSA pages."))
