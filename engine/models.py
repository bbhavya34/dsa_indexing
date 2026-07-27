from django.db import models


class Page(models.Model):
    url = models.URLField(max_length=500, unique=True)
    title = models.CharField(max_length=300)
    content = models.TextField()
    pagerank = models.FloatField(default=0.0, db_index=True)
    crawled_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-pagerank", "title"]

    def __str__(self):
        return self.title


class Link(models.Model):
    source = models.ForeignKey(Page, on_delete=models.CASCADE, related_name="outgoing_links")
    target_url = models.URLField(max_length=500)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["source", "target_url"],
                name="unique_page_link",
            )
        ]
        indexes = [models.Index(fields=["target_url"])]


class Term(models.Model):
    word = models.CharField(max_length=100, unique=True)
    idf_score = models.FloatField(default=0.0)

    class Meta:
        ordering = ["word"]

    def __str__(self):
        return self.word


class Posting(models.Model):
    term = models.ForeignKey(Term, on_delete=models.CASCADE, related_name="postings")
    page = models.ForeignKey(Page, on_delete=models.CASCADE, related_name="postings")
    tf_score = models.FloatField()

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["term", "page"],
                name="unique_term_page",
            )
        ]
        indexes = [
            models.Index(fields=["term", "page"]),
            models.Index(fields=["page", "term"]),
        ]
