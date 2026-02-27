from django.urls import path
from .views import ProjectCreateView, ApplyProjectView

urlpatterns = [
    path('create/', ProjectCreateView.as_view()),
    path('apply/', ApplyProjectView.as_view()),
]