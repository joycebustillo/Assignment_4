from django.urls import path
from .views import (
    ArticleListAPIView, ArticleDetailAPIView, DemoDashboardView,
    JobListAPIView, JobDetailAPIView
)

urlpatterns = [
    path('', DemoDashboardView.as_view(), name='demo-dashboard'),
    path('articles/', ArticleListAPIView.as_view(), name='article-list'),
    path('articles/<int:pk>/', ArticleDetailAPIView.as_view(), name='article-detail'),
    path('jobs/', JobListAPIView.as_view(), name='job-list'),
    path('jobs/<int:pk>/', JobDetailAPIView.as_view(), name='job-detail'),
]