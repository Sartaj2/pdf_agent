from django.contrib import admin
from django.urls import path
from .views import ChatView, UploadPdf

urlpatterns = [
    path("admin/", admin.site.urls),
    path("upload/", UploadPdf.as_view(), name="upload-pdf"),
    path("chat/", ChatView.as_view(), name="chat"),
]
