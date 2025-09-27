from django.urls import path
from .views import PollListView, PollCreateView, PollDetailView

urlpatterns = [
    path("", PollListView.as_view(), name="poll_list"),
    path("create/", PollCreateView.as_view(), name="poll_create"),
    path("<int:poll_id>/", PollDetailView.as_view(), name="poll_detail"),
]
