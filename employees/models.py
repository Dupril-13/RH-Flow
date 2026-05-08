from django.db import models
from django.contrib.auth.models import AbstractUser, BaseUserManager

class UserManager(BaseUserManager):
    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError("L'adresse email est obligatoire")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    objects = UserManager()

    def __str__(self):
        return self.email


class Departement(models.Model):
    nom = models.CharField(max_length=100, unique=True)

    class Meta:
        verbose_name_plural = "Départements"

    def __str__(self):
        return self.nom


class Employe(models.Model):
    STATUS_CHOICES = [
        ('ACTIF', 'Actif'),
        ('CONGE', 'En Congé'),
        ('DEPART', 'Départ'),
    ]

    nom = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    poste = models.CharField(max_length=150)
    salaire = models.DecimalField(max_digits=12, decimal_places=2)
    photo = models.ImageField(upload_to='employees/', blank=True, null=True)
    statut = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIF')
    departement = models.ForeignKey(Departement, on_delete=models.PROTECT, related_name='employes')
    date_embauche = models.DateField(auto_now_add=True)
    date_naissance = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ['nom']
        verbose_name = "Employé"

    def __str__(self):
        return f"{self.nom} - {self.poste}"