from django.contrib import admin
from django.urls import path
from resumes.views import UploadView, ResumeListView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', UploadView.as_view(), name='upload'),
    path('resumes/', ResumeListView.as_view(), name='resume_list'),
]
