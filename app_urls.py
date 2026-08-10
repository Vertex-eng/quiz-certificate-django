from django.urls import path
from . import views

urlpatterns = [
    path("", views.login_view, name="login"),
    path("home/", views.home, name="home"),
    path("submit_result/", views.submit_result, name="submit_result"),
    path("results/", views.get_results, name="get_results"),
    path("results/<str:student_name>/", views.get_student_results, name="get_student_results"),
    path("summary/", views.summary, name="summary"),
    path("verification/", views.verification, name="verification"),
    path("preview/", views.preview, name="preview"),
]
