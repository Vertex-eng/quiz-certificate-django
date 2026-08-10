import json
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Avg
from django.shortcuts import render
from .models import QuizResult

@csrf_exempt
def submit_result(request):
    if request.method == "POST":
        data = json.loads(request.body)

        result = QuizResult.objects.create(
            name=data.get("name", "Student"),
            quiz_title=data.get("quizTitle"),
            score=data.get("score"),
            total=data.get("total"),
            answers=data.get("answers"),
        )

        return JsonResponse({"status": "success", "id": result.id})

    return JsonResponse({"error": "Invalid method"}, status=400)


def get_results(request):
    results = list(QuizResult.objects.values())
    return JsonResponse(results, safe=False)


def get_student_results(request, student_name):
    """Get results for a specific student"""
    results = list(QuizResult.objects.filter(name__iexact=student_name).values())
    if results:
        return JsonResponse(results, safe=False)
    return JsonResponse({"error": "No results found for this student"}, status=404)


def summary(request):
    total_attempts = QuizResult.objects.count()
    avg_score = QuizResult.objects.aggregate(avg=Avg("score"))["avg"] or 0

    return JsonResponse({
        "total_attempts": total_attempts,
        "average_score": avg_score
    })


def home(request):
    """Serve the main quiz dashboard"""
    return render(request, 'all.html')


def verification(request):
    """Serve the certificate verification page"""
    return render(request, 'verification.html')


def preview(request):
    """Serve the certificate preview page"""
    return render(request, 'preview.html')


def login_view(request):
    """Serve the login page as the first page of the site."""
    return render(request, 'login.html')
