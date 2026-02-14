from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .models import ETLJob

def jobs_list(request):
    jobs = ETLJob.objects.all().order_by('-last_run_at')
    return render(request, "jobs/list.html", {"jobs": jobs})

def create_job(request):
    if request.method == "POST":
        name = request.POST.get("name")
        if name:
           ETLJob.objects.create(name=name, status="PENDING", records_processed=0)
    return redirect("/jobs/")

def run_job(request, job_id):
    job = get_object_or_404(ETLJob, id=job_id)
    job.status = "RUNNING"
    job.save()

    import random, time
    time.sleep(1)
    job.records_processed = random.randint(10, 500)
    job.status = random.choice(["SUCCESS", "FAILED"])
    job.last_run_at = timezone.now()
    job.save()

    return redirect("/jobs/")

def retry_job(request, job_id):
    job = get_object_or_404(ETLJob, id=job_id)
    job.status = "RUNNING"
    job.save()

    import random, time
    time.sleep(1)
    job.records_processed = random.randint(10, 500)
    job.status = random.choice(["SUCCESS", "FAILED"])
    job.last_run_at = timezone.now()
    job.save()

    return redirect("/jobs/")

from django.views.decorators.http import require_POST

@require_POST
def delete_job(request, job_id):
    job = get_object_or_404(ETLJob, id=job_id)
    job.delete()
    return redirect("/jobs/")
