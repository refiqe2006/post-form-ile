from django.urls import path
from .views import report_post

urlpatterns = [
    path("report/<slug:slug>/", report_post, name="report-post"),
]    