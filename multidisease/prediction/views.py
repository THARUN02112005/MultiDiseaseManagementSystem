from django.shortcuts import render, redirect
import json
from prediction.ml_model import predict_diseases
from django.http import HttpResponse
from datetime import datetime
from django.contrib.auth.decorators import login_required
from .models import PredictionRecord, Feedback
from django.contrib import messages

# PDF
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

# ------------ VALUE MAP FOR INPUT CONVERSION --------------
value_map = {
    "low": 1,
    "moderate": 2,
    "medium": 2,
    "high": 3,
    "none": 0,
    "yes": 1,
    "junk_none": 0,
    "junk_rarely": 1,
    "junk_sometimes": 2,
    "junk_often": 3,

}

def convert_value(v):
    if not v:
        return 0
    v = str(v).lower().strip()
    return value_map.get(v, float(v) if v.replace('.', '', 1).isdigit() else 0)


# ------------ LEVEL 1 ----------------
def level1(request):
    return render(request, "prediction/level1.html")


def save_basic(request):
    if request.method == "POST":
        age = request.POST.get("age")
        height = request.POST.get("height")
        weight = request.POST.get("weight")

        # basic server-side validation to avoid crashes
        try:
            h = float(height)
            w = float(weight)
            bmi = w / ((h / 100) ** 2)
        except Exception:
            # if invalid values provided, redirect back to level1 (could add message)
            messages.error(request, "Invalid height or weight values.")
            return redirect("level1")

        # ensure age is numeric and within expected range
        try:
            age_val = int(age)
            if age_val <= 0 or age_val > 120:
                messages.error(request, "Please enter a valid age.")
                return redirect("level1")
        except Exception:
            messages.error(request, "Please enter a numeric age.")
            return redirect("level1")

        request.session["basic"] = {
            "age": age,
            "height": height,
            "weight": weight,
            "bmi": bmi,
        }
        return redirect("level2")

    return redirect("level1")


# ------------ LEVEL 2 ----------------
def level2(request):
    return render(request, "prediction/level2.html")


def save_diet(request):
    if request.method == "POST":
        request.session["diet"] = {
            "diet": request.POST.get("diet"),
            "calories": request.POST.get("calories"),
            "sugar": request.POST.get("sugar"),
            "junk": request.POST.get("junk"),
        }
        return redirect("level3")

    return redirect("level2")


# ------------ LEVEL 3 ----------------
def level3(request):
    return render(request, "prediction/level3.html")


def save_lifestyle(request):
    if request.method == "POST":
        request.session["lifestyle"] = {
            "activity": request.POST.get("activity"),
            "sleep": request.POST.get("sleep"),
            "water": request.POST.get("water"),
            "stress": request.POST.get("stress"),
            "smoke": request.POST.get("smoke"),
            "alcohol": request.POST.get("alcohol"),
        }
        return redirect("level4")

    return redirect("level3")


# ------------ LEVEL 4 ----------------
def level4(request):
    return render(request, "prediction/level4.html")


def save_family(request):
    if request.method == "POST":
        request.session["family"] = {
            "fh_diabetes": request.POST.get("fh_diabetes"),
            "fh_heart": request.POST.get("fh_heart"),
            "fh_obesity": request.POST.get("fh_obesity"),
        }
        return redirect("result")

    return redirect("level4")


# ------------ RESULT PAGE ----------------
@login_required
def result_page(request):

    basic = request.session.get("basic")
    diet = request.session.get("diet")
    lifestyle = request.session.get("lifestyle")

    if not (basic and diet and lifestyle):
        return redirect("level1")

    # ML model input
    input_data = [
        float(basic["age"]),
        float(basic["height"]),
        float(basic["weight"]),
        float(basic["bmi"]),

        convert_value(lifestyle["activity"]),
        convert_value(lifestyle["sleep"]),
        convert_value(lifestyle["water"]),
        convert_value(lifestyle["stress"]),
        convert_value(lifestyle["smoke"]),
        convert_value(lifestyle["alcohol"]),

        float(diet["calories"]),
        float(diet["sugar"]),
        convert_value(diet["diet"]),
        convert_value(diet["junk"]),

        120,
        80,
    ]

    results = predict_diseases(input_data)

    # SAVE TO DATABASE
    PredictionRecord.objects.create(
        user=request.user,
        diabetes=results.get("diabetes", 0),
        heart=results.get("heart", 0),
        obesity=results.get("obesity", 0),
        hypertension=results.get("hypertension", 0),
        cholesterol=results.get("cholesterol", 0)
    )

    precautions = []
    if results.get("diabetes", 0) > 50: precautions.append("Reduce sugar intake.")
    if results.get("heart", 0) > 50: precautions.append("Avoid fatty foods.")
    if results.get("obesity", 0) > 50: precautions.append("Exercise regularly.")
    if results.get("hypertension", 0) > 50: precautions.append("Reduce salt intake.")
    if results.get("cholesterol", 0) > 50: precautions.append("Avoid junk food.")

    if not precautions:
        precautions = ["You are healthy. Maintain your lifestyle!"]

    # STORE for PDF DOWNLOAD
    request.session["latest_results"] = results
    request.session["latest_precautions"] = precautions

    context = {
        "results": results,
        "precautions": precautions,
    }

    return render(request, "prediction/final_result.html", context)


# ------------ PDF DOWNLOAD ----------------
@login_required
def download_pdf(request):

    results = request.session.get("latest_results", {})
    precautions = request.session.get("latest_precautions", [])

    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = "attachment; filename=health_report.pdf"

    p = canvas.Canvas(response, pagesize=letter)
    y = 750

    p.setFont("Helvetica-Bold", 18)
    p.drawString(50, y, "Health Prediction Report")
    y -= 40

    p.setFont("Helvetica", 12)
    for k, v in results.items():
        p.drawString(60, y, f"{k.title()}: {v}%")
        y -= 20

    y -= 20
    p.setFont("Helvetica-Bold", 14)
    p.drawString(50, y, "Precautions:")
    y -= 20

    p.setFont("Helvetica", 12)
    for line in precautions:
        p.drawString(60, y, "- " + line)
        y -= 15

    p.save()
    return response


# ------------ LEARN MORE PAGE ----------------
def learn_more(request):
    return render(request, "prediction/learn_more.html")


@login_required
def history(request):
    records = PredictionRecord.objects.filter(user=request.user).order_by('-date')
    return render(request, "prediction/history.html", {"records": records})


def profile_page(request):
    return render(request, "profile.html")


def edit_profile(request):
    return render(request, "edit_profile.html")


def feedback_page(request):
    """
    Feedback: supports anonymous feedback (user may be unauthenticated).
    If user is logged in, email and user reference will be saved.
    The success message is tagged with extra_tags='feedback' so templates
    can filter and show only feedback-related messages.
    """
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        rating = request.POST.get("rating", "").strip()
        message = request.POST.get("message", "").strip()

        # Basic validation
        if not name or not rating or not message:
            messages.error(request, "Please fill all feedback fields.", extra_tags="feedback")
            return redirect("feedback")

        email = request.user.email if request.user.is_authenticated else None

        Feedback.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            email=email,
            rating=rating,
            message=message
        )

        # tag the message so only feedback templates that filter for 'feedback' show it
        messages.success(request, "Thank you for your feedback!", extra_tags="feedback")

        return redirect("feedback")

    return render(request, "prediction/feedback.html")
