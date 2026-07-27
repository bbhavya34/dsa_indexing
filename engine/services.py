import math
import re
from collections import Counter, defaultdict

from django.db import transaction

from .models import Link, Page, Posting, Term


WORD_PATTERN = re.compile(r"\b[a-z][a-z0-9]{2,}\b")


def tokenize(text):
    return WORD_PATTERN.findall(text.lower())


def make_snippet(content, words, length=240):
    normalized = " ".join(content.split())
    if not normalized:
        return "No preview available."

    lowered = normalized.lower()
    positions = [lowered.find(word) for word in words if lowered.find(word) >= 0]
    start = max(0, min(positions) - 70) if positions else 0
    end = min(len(normalized), start + length)
    prefix = "…" if start else ""
    suffix = "…" if end < len(normalized) else ""
    return f"{prefix}{normalized[start:end].strip()}{suffix}"


def search_pages(query, limit=10):
    words = list(dict.fromkeys(tokenize(query)))
    if not words:
        return []

    terms = {term.word: term for term in Term.objects.filter(word__in=words)}
    if len(terms) != len(words):
        return []

    page_scores = defaultdict(float)
    matched_terms = defaultdict(set)
    postings = Posting.objects.filter(term__word__in=words).select_related("term", "page")

    for posting in postings:
        page_scores[posting.page_id] += posting.tf_score * posting.term.idf_score
        matched_terms[posting.page_id].add(posting.term.word)

    candidate_ids = [
        page_id
        for page_id, matched in matched_terms.items()
        if len(matched) == len(words)
    ]
    pages = Page.objects.in_bulk(candidate_ids)

    ranked = []
    for page_id in candidate_ids:
        page = pages[page_id]
        relevance = page_scores[page_id]
        score = relevance * (1.0 + page.pagerank)
        ranked.append(
            {
                "page": page,
                "score": score,
                "snippet": make_snippet(page.content, words),
            }
        )

    ranked.sort(key=lambda item: item["score"], reverse=True)
    return ranked[:limit]


@transaction.atomic
def build_index():
    pages = list(Page.objects.only("id", "content"))
    Posting.objects.all().delete()
    Term.objects.all().delete()

    if not pages:
        return {"pages": 0, "terms": 0, "postings": 0}

    word_counts_by_page = {}
    document_frequency = Counter()

    for page in pages:
        counts = Counter(tokenize(page.content))
        word_counts_by_page[page.id] = counts
        document_frequency.update(counts.keys())

    terms = [
        Term(word=word, idf_score=math.log(len(pages) / frequency))
        for word, frequency in document_frequency.items()
    ]
    Term.objects.bulk_create(terms, batch_size=2000)
    term_ids = dict(Term.objects.values_list("word", "id"))

    postings = []
    for page in pages:
        counts = word_counts_by_page[page.id]
        total_words = sum(counts.values())
        if not total_words:
            continue
        postings.extend(
            Posting(
                term_id=term_ids[word],
                page_id=page.id,
                tf_score=count / total_words,
            )
            for word, count in counts.items()
        )
    Posting.objects.bulk_create(postings, batch_size=5000)

    return {
        "pages": len(pages),
        "terms": len(terms),
        "postings": len(postings),
    }


@transaction.atomic
def calculate_pagerank(damping=0.85, iterations=100, tolerance=1e-9):
    page_ids = list(Page.objects.values_list("id", flat=True))
    if not page_ids:
        return {}

    url_to_id = dict(Page.objects.values_list("url", "id"))
    outgoing = defaultdict(list)
    for source_id, target_url in Link.objects.values_list("source_id", "target_url"):
        target_id = url_to_id.get(target_url)
        if target_id is not None:
            outgoing[source_id].append(target_id)

    count = len(page_ids)
    ranks = {page_id: 1.0 / count for page_id in page_ids}

    for _ in range(iterations):
        dangling = sum(
            ranks[page_id] for page_id in page_ids if not outgoing.get(page_id)
        )
        base = (1.0 - damping) / count + damping * dangling / count
        new_ranks = {page_id: base for page_id in page_ids}

        for source_id, targets in outgoing.items():
            if not targets:
                continue
            share = damping * ranks[source_id] / len(targets)
            for target_id in targets:
                new_ranks[target_id] += share

        delta = sum(abs(new_ranks[page_id] - ranks[page_id]) for page_id in page_ids)
        ranks = new_ranks
        if delta < tolerance:
            break

    pages = list(Page.objects.filter(id__in=page_ids))
    for page in pages:
        page.pagerank = ranks[page.id]
    Page.objects.bulk_update(
        pages,
        ["pagerank"],
        batch_size=1000,
    )
    return ranks
