from django.contrib import admin
from django.urls import path, include, re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

schema_view = get_schema_view(
    openapi.Info(
        title="Online Poll API",
        default_version="v1",
        description="API documentation for the Online Poll project",
        terms_of_service="https://policies.google.com/terms",
        contact=openapi.Contact(email="dkdzrekey001@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/polls/", include("polls.urls")),
    path("api/votes/", include("votes.urls")),
    path("api/results/", include("results.urls")),
    path("api/users/", include("users.urls")),


    # Swagger docs at /api/docs
    path("api/docs/", schema_view.with_ui("swagger", cache_timeout=0), name="api-docs"),
    path("api/redoc/", schema_view.with_ui("redoc", cache_timeout=0), name="api-redoc"),
    re_path(r"^api/docs(?P<format>\.json|\.yaml)$", schema_view.without_ui(cache_timeout=0), name="schema-json"),
]
