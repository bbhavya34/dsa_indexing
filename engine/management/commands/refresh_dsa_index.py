from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Crawl DSA pages and rebuild the search index in one command."

    def add_arguments(self, parser):
        parser.add_argument("--max-pages", type=int, default=100)
        parser.add_argument("--reset", action="store_true")

    def handle(self, *args, **options):
        crawl_args = ["--max-pages", str(options["max_pages"])]
        if options["reset"]:
            crawl_args.append("--reset")
        call_command("crawl_dsa", *crawl_args)
        call_command("build_search_index")
