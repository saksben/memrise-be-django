from django.urls import path, include

urlpatterns = [
    path("", include("memrise.backend.urls")),
]
