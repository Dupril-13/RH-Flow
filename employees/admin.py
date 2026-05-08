from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Departement, Employe, User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('email',)
    list_filter = ('is_staff', 'is_active')


@admin.register(Departement)
class DepartementAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    search_fields = ('nom',)


@admin.register(Employe)
class EmployeAdmin(admin.ModelAdmin):
    list_display = ('nom', 'poste', 'departement', 'statut', 'salaire', 'date_embauche')
    list_filter = ('statut', 'departement')
    search_fields = ('nom', 'email', 'poste')
    readonly_fields = ('date_embauche',)
    
    fieldsets = (
        ("Informations personnelles", {'fields': ('nom', 'email', 'date_naissance', 'photo')}),
        ("Professionnelles", {'fields': ('poste', 'salaire', 'departement', 'statut')}),
    )