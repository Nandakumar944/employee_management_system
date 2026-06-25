from django.urls import path
from . import views

urlpatterns = [
    path('employees/', views.employee_list_view, name='employee_list'),
    path('employees/<int:employee_id>/', views.employee_details_view, name='employee_details'),
]