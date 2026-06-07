from django.shortcuts import render, redirect
from .models import Job, AddUser

# Create your views here.

def Home(request):
    return render(request, "home.html")


def User(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        mobile_number = request.POST.get("mobile_number")

        AddUser.objects.create(
            username=username,
            password=password,
            mobile_number=mobile_number
        )

        return redirect('home.html')

    return render(request, "adduser.html")


def AddJob(request):
    if request.method == "POST":
        Job.objects.create(
            title=request.POST.get("title"),
            company_name=request.POST.get("company_name"),
            location=request.POST.get("location"),
            salary=request.POST.get("salary"),
            experience=request.POST.get("experience"),
            job_type=request.POST.get("job_type"),
            description=request.POST.get("description")
        )

        return redirect('viewjobs.html')

    return render(request, "addjob.html")


def ViewJobs(request):
    jobs = Job.objects.all()
    return render(request, "viewjobs.html", {"jobs": jobs})


def EditJob(request, id):
    job = Job.objects.get(id=id)
    return render(request, "editjob.html", {"job": job})


def UpdateJob(request, id):
    job = Job.objects.get(id=id)

    if request.method == "POST":
        job.title = request.POST.get("title")
        job.company_name = request.POST.get("company_name")
        job.location = request.POST.get("location")
        job.salary = request.POST.get("salary")
        job.experience = request.POST.get("experience")
        job.job_type = request.POST.get("job_type")
        job.description = request.POST.get("description")

        job.save()

        return redirect('viewjobs.html')

    return render(request, "editjob.html", {"job": job})


def DeleteJob(request, id):
    job = Job.objects.get(id=id)
    job.delete()

    return redirect('viewjobs.html')