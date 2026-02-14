from django.shortcuts import render
from ETLOPERATIONS.apps.jobs.models import ETLJob

def dashboard_home(request):
    total_jobs = ETLJob.objects.count()
    running_jobs = ETLJob.objects.filter(status="RUNNING").count()
    success_jobs = ETLJob.objects.filter(status="SUCCESS").count()
    failed_jobs = ETLJob.objects.filter(status="FAILED").count()

    context = {
        "total_jobs": total_jobs,
        "running_jobs": running_jobs,
        "success_jobs": success_jobs,
        "failed_jobs": failed_jobs,
    }
    return render(request, "dashboard/home.html", context)
