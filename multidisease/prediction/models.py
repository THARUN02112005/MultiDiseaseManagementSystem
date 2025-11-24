from django.db import models
from django.contrib.auth.models import User


class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    rating = models.CharField(max_length=50)
    message = models.TextField()
    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Feedback from {self.name}"


class PredictionReport(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # --- Personal & Medical Info ---
    age = models.FloatField()
    height = models.FloatField()
    weight = models.FloatField()
    bmi = models.FloatField()

    # --- Lifestyle Data ---
    activity = models.CharField(max_length=50)
    sleep = models.CharField(max_length=50)
    water = models.CharField(max_length=50)
    stress = models.CharField(max_length=50)
    smoke = models.CharField(max_length=50)
    alcohol = models.CharField(max_length=50)

    # --- Diet Data ---
    calories = models.CharField(max_length=50)
    sugar = models.CharField(max_length=50)
    diet = models.CharField(max_length=50)
    junk = models.CharField(max_length=50)

    # --- Medical Readings ---
    bp_sys = models.CharField(max_length=10)
    bp_dia = models.CharField(max_length=10)
    family = models.CharField(max_length=50)

    # --- Prediction Scores ---
    diabetes = models.FloatField()
    heart = models.FloatField()
    obesity = models.FloatField()
    hypertension = models.FloatField()
    cholesterol = models.FloatField()

    # --- Precautions (Fix for your error) ---
    precautions = models.TextField(blank=True, null=True)

    # --- Timestamp ---
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report {self.id} - {self.user.username}"


class PredictionRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    diabetes = models.FloatField()
    heart = models.FloatField()
    obesity = models.FloatField()
    hypertension = models.FloatField()
    cholesterol = models.FloatField()

    date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.date}"