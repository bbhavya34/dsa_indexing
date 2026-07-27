from django.contrib import admin

from .models import Link, Page, Posting, Term


@admin.register(Page)
class PageAdmin(admin.ModelAdmin):
    list_display = ("title", "url", "pagerank", "crawled_at")
    search_fields = ("title", "url", "content")
    ordering = ("-pagerank",)


admin.site.register(Link)
admin.site.register(Term)
admin.site.register(Posting)
