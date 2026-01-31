from django.urls import path
from .views import report_post
from .views import create_post

urlpatterns = [
    path("report/<slug:slug>/", report_post, name="report-post"),
    path('create/', create_post, name='create-post'),
]    