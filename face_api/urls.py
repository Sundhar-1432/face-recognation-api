
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('face_app/', include('face_app.urls')),
    path('admin/', admin.site.urls),
]
