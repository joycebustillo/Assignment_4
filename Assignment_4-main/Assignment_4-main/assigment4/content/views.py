from rest_framework import generics
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.pagination import PageNumberPagination
from .models import Article, JobPosting
from .serializers import ArticleSerializer, JobPostingSerializer
from django.views.generic import TemplateView

# Add this above your API views
class DemoDashboardView(TemplateView):
    template_name = 'content/demo.html'

# Custom Pagination
class ArticlePagination(PageNumberPagination):
    page_size = 5
    page_size_query_param = 'page_size'


class JobPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'


class ArticleListAPIView(generics.ListAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    pagination_class = ArticlePagination
    
    # Search Engine Features
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['source', 'is_premium'] # Exact match filter
    search_fields = ['title', 'content']        # Text search
    ordering_fields = ['created_at']            # Sorting

class ArticleDetailAPIView(generics.RetrieveAPIView):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer
    # No permission classes strictly required here because 
    # the serializer handles the read-only paywall logic securely.


class JobListAPIView(generics.ListAPIView):
    """
    List all job postings with search, filter, and pagination.
    Supports:
    - search: Search by title and description
    - location: Filter by location
    - ordering: Order by created_at
    - pagination: 10 jobs per page
    """
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer
    pagination_class = JobPagination
    
    # Search Engine Features
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['location']          # Exact match filter by location
    search_fields = ['title', 'description'] # Text search in title and description
    ordering_fields = ['created_at']         # Sorting by created_at
    ordering = ['-created_at']               # Default ordering (newest first)


class JobDetailAPIView(generics.RetrieveAPIView):
    """
    Retrieve a single job posting.
    Sensitive fields are masked for non-Premium users.
    """
    queryset = JobPosting.objects.all()
    serializer_class = JobPostingSerializer