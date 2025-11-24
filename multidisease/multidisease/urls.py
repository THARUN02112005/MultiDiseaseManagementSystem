from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render, redirect

def dashboard(request):
    return render(request, "dashboard.html")

def learn_more(request):
    return render(request, "prediction/learn_more.html")

urlpatterns = [

    # 🔥 FIX 1: Root URL redirect (must be first)
    path("", lambda request: redirect("/accounts/login/")),

    # Optional but useful
    path("login/", lambda request: redirect("/accounts/login/")),
    path("signup/", lambda request: redirect("/accounts/signup/")),

    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),
    path("predict/", include("prediction.urls")),
    path("dashboard/", dashboard, name="dashboard"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
