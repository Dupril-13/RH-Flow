from django.urls import path
from .views import login_view, logout_view, DashboardView

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    # ... les autres urls suivrons
]