from collections import deque
from urllib.parse import unquote, urljoin, urlparse

import requests
from bs4 import BeautifulSoup
from django.db import transaction

from .models import Link, Page


SEEDS = [
    "https://en.wikipedia.org/wiki/Data_structure",
    "https://en.wikipedia.org/wiki/Algorithm",
    "https://en.wikipedia.org/wiki/Analysis_of_algorithms",
]

TOPIC_MARKERS = {
    "algorithm",
    "array",
    "binary",
    "complexity",
    "computer_science",
    "data_structure",
    "dynamic_programming",
    "graph",
    "hash",
    "heap",
    "linked_list",
    "queue",
    "recursion",
    "search",
    "sort",
    "stack",
    "tree",
    "traversal",
}

EXCLUDED_NAMESPACES = {
    "category:",
    "file:",
    "help:",
    "portal:",
    "special:",
    "talk:",
    "template:",
    "wikipedia:",
}


def normalize_wikipedia_url(base_url, href):
    url = urljoin(base_url, href)
    parsed = urlparse(url)
    if parsed.netloc != "en.wikipedia.org" or not parsed.path.startswith("/wiki/"):
        return None
    if parsed.fragment or parsed.query:
        return None

    article = unquote(parsed.path.removeprefix("/wiki/")).lower()
    if not article or any(namespace in article for namespace in EXCLUDED_NAMESPACES):
        return None
    return f"https://en.wikipedia.org{parsed.path}"


def is_dsa_related(url):
    article = unquote(urlparse(url).path).lower().replace("-", "_")
    return any(marker in article for marker in TOPIC_MARKERS)


def fetch_page(session, url, timeout=15):
    response = session.get(url, timeout=timeout)
    response.raise_for_status()
    final_url = normalize_wikipedia_url(response.url, response.url)
    if final_url and final_url != url and not is_dsa_related(final_url):
        return None
    url = final_url or url
    soup = BeautifulSoup(response.text, "html.parser")

    title_node = soup.select_one("#firstHeading")
    paragraphs = soup.select("#mw-content-text p")
    content = " ".join(
        paragraph.get_text(" ", strip=True)
        for paragraph in paragraphs
        if paragraph.get_text(" ", strip=True)
    )
    if not content:
        return None

    links = {
        normalized
        for tag in soup.select("#mw-content-text a[href]")
        if (normalized := normalize_wikipedia_url(url, tag.get("href", "")))
        and is_dsa_related(normalized)
    }
    title = title_node.get_text(" ", strip=True) if title_node else url.rsplit("/", 1)[-1]
    return {"url": url, "title": title, "content": content, "links": sorted(links)}


def crawl(max_pages=100):
    queue = deque(SEEDS)
    queued = set(SEEDS)
    visited = set()
    documents = []
    session = requests.Session()
    session.headers.update(
        {
            "User-Agent": (
                "DSASearch/1.0 (educational bounded crawler; "
                "contact: local-development@example.invalid)"
            )
        }
    )

    while queue and len(documents) < max_pages:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)

        try:
            document = fetch_page(session, url)
        except requests.RequestException:
            continue
        if document is None:
            continue

        documents.append(document)
        for link in document["links"]:
            if link not in visited and link not in queued:
                queue.append(link)
                queued.add(link)

    return documents


@transaction.atomic
def save_documents(documents, reset=False):
    if reset:
        Page.objects.all().delete()

    page_by_url = {}
    for document in documents:
        page, _ = Page.objects.update_or_create(
            url=document["url"],
            defaults={
                "title": document["title"],
                "content": document["content"],
            },
        )
        page_by_url[page.url] = page

    Link.objects.filter(source__in=page_by_url.values()).delete()
    links = [
        Link(source=page_by_url[document["url"]], target_url=target_url)
        for document in documents
        for target_url in document["links"]
    ]
    Link.objects.bulk_create(links, batch_size=2000, ignore_conflicts=True)
    return len(page_by_url)
