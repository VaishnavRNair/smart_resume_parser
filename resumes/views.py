from django.views import View
from django.shortcuts import render
from .forms import ResumeUploadForm
from django.views.generic import ListView
from .models import ParsedResume

class UploadView(View):
    def get(self, request):
        return render(request, 'resumes/upload.html', {'form': ResumeUploadForm()})

class ResumeListView(ListView):
    model = ParsedResume
    template_name = 'resumes/list.html'
