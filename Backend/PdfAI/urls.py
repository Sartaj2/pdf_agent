from django.contrib import admin
from django.urls import path
from .views import UploadPdf, post

urlpatterns = [
    path("admin/", admin.site.urls),
    path("upload/", UploadPdf.as_view(), name="upload-pdf"),
    path("chat/", post, name="chat"),
]
