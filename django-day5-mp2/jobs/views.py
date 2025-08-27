from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Job
from django.contrib import messages

def job_list(request):
    jobs = Job.objects.all()
    return render(request, "jobs/job_list.html", {"jobs": jobs})

@login_required
def apply_job(request, job_id):
    job = get_object_or_404(Job, id=job_id)
    messages.success(request, f"You have applied for {job.title} successfully!")
    return render(request, "jobs/apply.html", {"job": job})
