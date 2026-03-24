from django.urls import path
from . import views

urlpatterns = [
    path('', views.org_list, name='org_list'), 
    path('donation/new/', views.donation_create, name='donation_create'),
    path('donation/<int:pk>/edit/', views.donation_edit, name='donation_edit'),
    path('donation/<int:pk>/delete/', views.donation_delete, name='donation_delete'),
    path('reports/', views.org_reports, name='org_reports'),
]