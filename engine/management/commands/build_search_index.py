from django.core.management.base import BaseCommand

from engine.services import build_index, calculate_pagerank


class Command(BaseCommand):
    help = "Rebuild the TF-IDF index and PageRank values from SQLite pages."

    def handle(self, *args, **options):
        stats = build_index()
        ranks = calculate_pagerank()
        self.stdout.write(
            self.style.SUCCESS(
                f"Indexed {stats['pages']} pages, {stats['terms']} terms, "
                f"{stats['postings']} postings; ranked {len(ranks)} pages."
            )
        )
