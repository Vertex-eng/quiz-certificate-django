from django.db import models

class QuizResult(models.Model):
    name = models.CharField(max_length=100)
    quiz_title = models.CharField(max_length=100)
    score = models.IntegerField()
    total = models.IntegerField()
    answers = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.quiz_title} - {self.score}/{self.total}"
