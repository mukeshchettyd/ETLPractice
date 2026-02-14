from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("ETLOPERATIONS.apps.dashboard.urls")),
    path("jobs/", include("ETLOPERATIONS.apps.jobs.urls")),
]
