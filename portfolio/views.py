from django.shortcuts import render

def home(request):
    skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Power BI",
        "Tableau",
        "React",
        "Django"
    ]
    return render(request, "index.html", {"skills": skills})