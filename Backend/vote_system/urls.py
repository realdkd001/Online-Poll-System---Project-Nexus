from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("polls/", include("polls.urls")),
    path("votes/", include("votes.urls")),
    path("results/", include("results.urls")),
]
