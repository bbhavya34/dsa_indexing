from django.http import JsonResponse
from django.shortcuts import render

from .library import DSA_LIBRARY, search_library
from .models import Page, Term
from .services import search_pages


def home(request):
    return render(
        request,
        "engine/home.html",
        {
            "query": "",
            "results": [],
            "page_count": Page.objects.count(),
            "term_count": Term.objects.count(),
            "active_view": "search",
        },
    )


def search_results(request):
    query = request.GET.get("q", "").strip()
    results = search_pages(query) if query else []
    return render(
        request,
        "engine/home.html",
        {
            "query": query,
            "results": results,
            "page_count": Page.objects.count(),
            "term_count": Term.objects.count(),
            "active_view": "search",
        },
    )


def library(request):
    query = request.GET.get("q", "").strip()
    return render(
        request,
        "engine/home.html",
        {
            "query": query,
            "library_results": search_library(query) if query else [],
            "library_count": len(DSA_LIBRARY),
            "page_count": Page.objects.count(),
            "term_count": Term.objects.count(),
            "active_view": "library",
        },
    )


def health(request):
    return JsonResponse(
        {
            "status": "ok",
            "pages": Page.objects.count(),
            "terms": Term.objects.count(),
        }
    )
