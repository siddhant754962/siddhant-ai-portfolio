
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Project, Skill, Education, ContactMessage


def home(request):
    context = {
        "projects": Project.objects.all(),
        "skills": Skill.objects.all(),
        "education": Education.objects.all(),
    }

    return render(request, "core/home.html", context)


def submit_contact(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        subject = request.POST.get("subject", "").strip()
        message = request.POST.get("message", "").strip()

        if name and email and subject and message:

            ContactMessage.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )

            messages.success(
                request,
                "Thank you! Your message has been sent successfully."
            )

        else:
            messages.error(
                request,
                "Please fill in all fields."
            )

    return redirect("home")
