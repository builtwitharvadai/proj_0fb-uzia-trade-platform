from django.contrib import admin
from django.http import JsonResponse
from django.urls import include, path


def health_check(_request):
    return JsonResponse({"status": "healthy"})


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/v1/", include(([], "api_v1"), namespace="v1")),
    path("health/", health_check, name="health-check"),
]
