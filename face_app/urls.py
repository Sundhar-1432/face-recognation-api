from django.urls import path
from .views import face_recognition

urlpatterns=[
    path('face_recognition/', face_recognition.as_view(), name='face_recognition')
]