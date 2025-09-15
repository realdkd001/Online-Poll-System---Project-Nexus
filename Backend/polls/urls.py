from django.urls import path
from . import views

urlpatterns = [
    path("", views.poll_list, name="poll_list"),                # GET all polls
    path("create/", views.poll_create, name="poll_create"),     # POST create poll
    path("<int:poll_id>/", views.poll_detail, name="poll_detail"),  # GET single poll
    path("<int:poll_id>/delete/", views.poll_delete, name="poll_delete"),  # DELETE poll (admin only)
]
