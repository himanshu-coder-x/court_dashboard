from django.urls import path
from .views import dashboard_view, search_suggestions, filter_cases, cases_view

urlpatterns = [
    path('', dashboard_view, name='dashboard'),
    path('cases/', cases_view, name='cases'),
    path('api/search-suggestions/', search_suggestions, name='search_suggestions'),
    path('api/filter-cases/', filter_cases, name='filter_cases'),
]
