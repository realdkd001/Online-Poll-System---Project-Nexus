from django.urls import path
from . import views

urlpatterns = [
    path("<int:poll_id>/", views.poll_results, name="poll_results"),  # GET poll results
]
