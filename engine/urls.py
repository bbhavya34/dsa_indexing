from django.urls import path

from . import views


app_name = "engine"

urlpatterns = [
    path("", views.home, name="home"),
    path("search/", views.search_results, name="search"),
    path("library/", views.library, name="library"),
    path("health/", views.health, name="health"),
]
