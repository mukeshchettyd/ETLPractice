from django.db import models
from ETLOPERATIONS.apps.jobs.models import ETLJob

class JobLog(models.Model):
    job = models.ForeignKey(ETLJob, on_delete=models.CASCADE, related_name="logs")
    status = models.CharField(max_length=20)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.job.name} - {self.status}"
