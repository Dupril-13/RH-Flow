from django.urls import path
from .views import (
    DashboardView, EmployeeListView, EmployeeCreateView,
    EmployeeUpdateView, EmployeeDeleteView, login_view, logout_view
)

app_name = 'employees'

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    
    path('employees/', EmployeeListView.as_view(), name='employee_list'),
    path('employees/add/', EmployeeCreateView.as_view(), name='employee_create'),
    path('employees/<int:pk>/edit/', EmployeeUpdateView.as_view(), name='employee_update'),
    path('employees/<int:pk>/delete/', EmployeeDeleteView.as_view(), name='employee_delete'),
]