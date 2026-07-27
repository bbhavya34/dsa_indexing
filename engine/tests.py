from django.test import SimpleTestCase, TestCase

from .crawler import is_dsa_related, normalize_wikipedia_url
from .library import DSA_LIBRARY, search_library
from .models import Page
from .services import calculate_pagerank, make_snippet, tokenize


class TokenizerTests(SimpleTestCase):
    def test_tokenizes_dsa_terms(self):
        self.assertEqual(
            tokenize("Binary-tree traversal: O(n)"),
            ["binary", "tree", "traversal"],
        )

    def test_snippet_centers_on_query(self):
        content = "A" * 100 + " dynamic programming solves overlapping subproblems."
        snippet = make_snippet(content, ["dynamic"])
        self.assertIn("dynamic programming", snippet)
        self.assertTrue(snippet.startswith("…"))


class CrawlerUrlTests(SimpleTestCase):
    def test_normalizes_wikipedia_article(self):
        self.assertEqual(
            normalize_wikipedia_url(
                "https://en.wikipedia.org/wiki/Algorithm",
                "/wiki/Binary_search",
            ),
            "https://en.wikipedia.org/wiki/Binary_search",
        )

    def test_rejects_non_article_and_fragment(self):
        self.assertIsNone(
            normalize_wikipedia_url(
                "https://en.wikipedia.org/wiki/Algorithm",
                "/wiki/Algorithm#History",
            )
        )
        self.assertIsNone(
            normalize_wikipedia_url(
                "https://en.wikipedia.org/wiki/Algorithm",
                "https://example.com/wiki/Binary_search",
            )
        )

    def test_dsa_topic_filter(self):
        self.assertTrue(is_dsa_related("https://en.wikipedia.org/wiki/Binary_search"))
        self.assertFalse(is_dsa_related("https://en.wikipedia.org/wiki/Renaissance"))


class PageRankTests(TestCase):
    def test_ranks_page_without_outgoing_links(self):
        page = Page.objects.create(
            url="https://example.com/dangling",
            title="Dangling page",
            content="A page without outgoing links.",
        )

        ranks = calculate_pagerank()

        self.assertEqual(ranks, {page.id: 1.0})


class LibraryTests(SimpleTestCase):
    def test_returns_relevant_topics_only_after_a_query(self):
        self.assertEqual(search_library(""), [])
        results = search_library("binary tree")
        self.assertEqual(results[0]["title"], "Binary search trees")
        self.assertTrue(all(topic["url"].startswith("https://") for topic in results))

    def test_every_topic_has_complete_learning_material(self):
        for topic in DSA_LIBRARY:
            self.assertIn("\n\n", topic["explanation"])
            self.assertEqual(set(topic["code"]), {"cpp", "java", "python"})
            self.assertTrue(all(topic["code"].values()))
            self.assertGreaterEqual(len(topic["questions"]), 3)
            self.assertTrue(
                all(
                    question[2].startswith("https://leetcode.com/problems/")
                    for question in topic["questions"]
                )
            )


class LibraryViewTests(TestCase):
    def test_library_hides_topics_until_searched(self):
        response = self.client.get("/library/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["library_results"], [])
        self.assertContains(response, "Enter a query to reveal relevant DSA topics")

    def test_library_search_uses_live_links(self):
        response = self.client.get("/library/", {"q": "binary tree"})
        self.assertContains(response, "Binary search trees")
        self.assertContains(response, "Reference implementation")
        self.assertContains(response, "Code editor")
        self.assertContains(
            response,
            'href="https://en.wikipedia.org/wiki/Binary_search_tree"',
            html=False,
        )
        self.assertNotContains(response, 'href="#"')
