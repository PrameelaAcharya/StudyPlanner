from django.shortcuts import render


def home(request):
    """Placeholder view for future planner UI."""
    return render(request, "planner/home.html", {})

