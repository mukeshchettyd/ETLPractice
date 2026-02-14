from django.urls import path
from .views import jobs_list, create_job, run_job, retry_job,delete_job

urlpatterns = [
    path("", jobs_list, name="jobs_list"),
    path("create/", create_job, name="create_job"),
    path("run/<int:job_id>/", run_job, name="run_job"),
    path("retry/<int:job_id>/", retry_job, name="retry_job"),
    path("delete/<int:job_id>/", delete_job, name="delete_job"),

]
