from django.shortcuts import render

def dashboard(request):
    context = {
        "research_projects": 0,
        "courses": 0,
        "grants": 0,
        "documents": 0,
        "conversations": 0,
    }

    return render(request, "core/dashboard.html", context)
