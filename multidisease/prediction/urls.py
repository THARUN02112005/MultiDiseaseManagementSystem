from django.urls import path
from prediction import views
from .views import profile_page
from . import views
from .views import profile_page, edit_profile
from .views import feedback_page



urlpatterns = [
    path("level1/", views.level1, name="level1"),
    path("save_basic/", views.save_basic, name="save_basic"),

    path("level2/", views.level2, name="level2"),
    path("save_diet/", views.save_diet, name="save_diet"),

    path("level3/", views.level3, name="level3"),
    path("save_lifestyle/", views.save_lifestyle, name="save_lifestyle"),

    path("level4/", views.level4, name="level4"),
    path("save_family/", views.save_family, name="save_family"),

    path("result/", views.result_page, name="result"),

    path("download_pdf/", views.download_pdf, name="download_pdf"),
    path("history/", views.history, name="history"),
    path("profile/", profile_page, name="profile"),
    path("edit-profile/", edit_profile, name="edit_profile"),
    path("feedback/", feedback_page, name="feedback"),

]
