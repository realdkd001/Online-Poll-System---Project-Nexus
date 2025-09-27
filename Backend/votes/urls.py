from django.urls import path
from . import views

urlpatterns = [
    path("<int:poll_id>/vote/", views.cast_vote, name="cast_vote"),        # POST vote
    path("<int:poll_id>/votes/", views.vote_list, name="vote_list"),       # GET all votes for a poll (admin/debug)
]
