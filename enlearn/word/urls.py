from django.urls import path, include
from .views import word_detail

urlpatterns = [
    path('word/<int:pk>/', word_detail, name='word_detail'),
]