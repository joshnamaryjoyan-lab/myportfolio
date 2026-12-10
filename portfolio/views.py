from django.shortcuts import render
from .models import AboutMe, Skill, Education, Achievement, Project

def home(request):

    about = AboutMe.objects.first()

    skills = Skill.objects.all()

    education = Education.objects.all()

    achievements = Achievement.objects.all()

    projects = Project.objects.all()

    context = {
        'about': about,
        'skills': skills,
        'education': education,
        'achievements': achievements,
        'projects': projects,
    }

    return render(request, 'portfolio/home.html', context)