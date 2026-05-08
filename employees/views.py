from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth import logout, authenticate, login
from django.shortcuts import redirect, render
from django.contrib import messages
from django.urls import reverse_lazy
from .models import Employe, Departement
from .forms import EmployeForm

# ===================== AUTH =====================
def login_view(request):
    if request.user.is_authenticated:
        return redirect('employees:dashboard')

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('employees:dashboard')
        else:
            messages.error(request, "Email ou mot de passe incorrect.")
    
    return render(request, 'registration/login.html')


def logout_view(request):
    logout(request)
    return redirect('employees:login')


# ===================== DASHBOARD =====================
class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        employes = Employe.objects.select_related('departement')
        
        context.update({
            'total_employes': employes.count(),
            'masse_salariale': sum(emp.salaire for emp in employes),
            'actifs': employes.filter(statut='ACTIF').count(),
            'conges': employes.filter(statut='CONGE').count(),
            'departs': employes.filter(statut='DEPART').count(),
            'recent_employes': employes.order_by('-date_embauche')[:5],
        })
        return context


# ===================== CRUD EMPLOYES =====================
class EmployeeListView(LoginRequiredMixin, ListView):
    model = Employe
    template_name = 'employee_list.html'
    context_object_name = 'employes'
    paginate_by = 15

    def get_queryset(self):
        qs = super().get_queryset().select_related('departement')
        dept = self.request.GET.get('departement')
        if dept:
            qs = qs.filter(departement__nom=dept)
        return qs.order_by('nom')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['departements'] = Departement.objects.all()
        return context


class EmployeeCreateView(LoginRequiredMixin, CreateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'employee_form.html'
    success_url = reverse_lazy('employees:employee_list')


class EmployeeUpdateView(LoginRequiredMixin, UpdateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'employee_form.html'
    success_url = reverse_lazy('employees:employee_list')


class EmployeeDeleteView(LoginRequiredMixin, DeleteView):
    model = Employe
    template_name = 'employee_confirm_delete.html'
    success_url = reverse_lazy('employees:employee_list')