import io
from tkinter import Canvas
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import get_object_or_404
from django.db.models import Q, F
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.db import models
from django.views.generic.detail import DetailView
from django.contrib import messages

from .models import (
    Achat, Vente, Conge, Employe,
    Client, Fournisseur, CategorieProduit, Produit
)
from .forms import (
    AchatForm, VenteForm, CongeForm, EmployeForm, CustomUserCreationForm,
    ClientForm, FournisseurForm, CategorieProduitForm, ProduitForm

)

# Vues pour les Achats
class AchatListView(ListView):
    model = Achat
    template_name = 'core/achat_list.html'
    context_object_name = 'achats'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(reference__icontains=search_query) |
                Q(fournisseur__nom__icontains=search_query) |
                Q(notes__icontains=search_query)
            )
        return queryset

class AchatCreateView(CreateView):
    model = Achat
    form_class = AchatForm
    template_name = 'core/achat_form.html'
    success_url = reverse_lazy('achat_list')

class AchatUpdateView(UpdateView):
    model = Achat
    form_class = AchatForm
    template_name = 'core/achat_form.html'
    success_url = reverse_lazy('achat_list')

class AchatDeleteView(DeleteView):
    model = Achat
    template_name = 'core/achat_confirm_delete.html'
    success_url = reverse_lazy('achat_list')

# Vues pour les Ventes
class VenteListView(ListView):
    model = Vente
    template_name = 'core/vente_list.html'
    context_object_name = 'ventes'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(reference__icontains=search_query) |
                Q(client__nom__icontains=search_query) |
                Q(notes__icontains=search_query)
            )
        return queryset

class VenteCreateView(CreateView):
    model = Vente
    form_class = VenteForm
    template_name = 'core/vente_form.html'
    success_url = reverse_lazy('vente_list')

class VenteUpdateView(UpdateView):
    model = Vente
    form_class = VenteForm
    template_name = 'core/vente_form.html'
    success_url = reverse_lazy('vente_list')

class VenteDeleteView(DeleteView):
    model = Vente
    template_name = 'core/vente_confirm_delete.html'
    success_url = reverse_lazy('vente_list')

# Vues pour les Congés
class CongeListView(ListView):
    model = Conge
    template_name = 'core/conge_list.html'
    context_object_name = 'conges'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        statut_filter = self.request.GET.get('statut')
        
        if search_query:
            queryset = queryset.filter(
                Q(employe__nom__icontains=search_query) |
                Q(employe__prenom__icontains=search_query) |
                Q(motif__icontains=search_query)
            )
        
        if statut_filter:
            queryset = queryset.filter(statut=statut_filter)
            
        return queryset

class CongeCreateView(CreateView):
    model = Conge
    form_class = CongeForm
    template_name = 'core/conge_form.html'
    success_url = reverse_lazy('conge_list')

class CongeUpdateView(UpdateView):
    model = Conge
    form_class = CongeForm
    template_name = 'core/conge_form.html'
    success_url = reverse_lazy('conge_list')

class CongeDeleteView(DeleteView):
    model = Conge
    template_name = 'core/conge_confirm_delete.html'
    success_url = reverse_lazy('conge_list')

def conge_approve(request, pk):
    conge = get_object_or_404(Conge, pk=pk)
    conge.statut = 'approuve'
    conge.save()
    return redirect('conge_list')

def conge_reject(request, pk):
    conge = get_object_or_404(Conge, pk=pk)
    conge.statut = 'refuse'
    conge.save()
    return redirect('conge_list')

# Vues pour les Employés
class EmployeListView(ListView):
    model = Employe
    template_name = 'core/employe_list.html'
    context_object_name = 'employes'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(nom__icontains=search_query) |
                Q(prenom__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(poste__icontains=search_query)
            )
        return queryset

class EmployeCreateView(CreateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'core/employe_form.html'
    success_url = reverse_lazy('employe_list')

class EmployeUpdateView(UpdateView):
    model = Employe
    form_class = EmployeForm
    template_name = 'core/employe_form.html'
    success_url = reverse_lazy('employe_list')

class EmployeDeleteView(DeleteView):
    model = Employe
    template_name = 'core/employe_confirm_delete.html'
    success_url = reverse_lazy('employe_list')

# Vues pour les Clients
class ClientListView(ListView):
    model = Client
    template_name = 'core/client_list.html'
    context_object_name = 'clients'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        type_filter = self.request.GET.get('type')
        
        if search_query:
            queryset = queryset.filter(
                Q(nom__icontains=search_query) |
                Q(contact__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(telephone__icontains=search_query)
            )
        
        if type_filter:
            queryset = queryset.filter(type_client=type_filter)
            
        return queryset

class ClientCreateView(CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'core/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientUpdateView(UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'core/client_form.html'
    success_url = reverse_lazy('client_list')

class ClientDeleteView(DeleteView):
    model = Client
    template_name = 'core/client_confirm_delete.html'
    success_url = reverse_lazy('client_list')

# Vues pour les Fournisseurs
class FournisseurListView(ListView):
    model = Fournisseur
    template_name = 'core/fournisseur_list.html'
    context_object_name = 'fournisseurs'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        type_filter = self.request.GET.get('type')
        
        if search_query:
            queryset = queryset.filter(
                Q(nom__icontains=search_query) |
                Q(contact__icontains=search_query) |
                Q(email__icontains=search_query) |
                Q(telephone__icontains=search_query)
            )
        
        if type_filter:
            queryset = queryset.filter(type_fournisseur=type_filter)
            
        return queryset

class FournisseurCreateView(CreateView):
    model = Fournisseur
    form_class = FournisseurForm
    template_name = 'core/fournisseur_form.html'
    success_url = reverse_lazy('fournisseur_list')

class FournisseurUpdateView(UpdateView):
    model = Fournisseur
    form_class = FournisseurForm
    template_name = 'core/fournisseur_form.html'
    success_url = reverse_lazy('fournisseur_list')

class FournisseurDeleteView(DeleteView):
    model = Fournisseur
    template_name = 'core/fournisseur_confirm_delete.html'
    success_url = reverse_lazy('fournisseur_list')

# Vues pour les Produits
class ProduitListView(ListView):
    model = Produit
    template_name = 'core/produit_list.html'
    context_object_name = 'produits'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        categorie_filter = self.request.GET.get('categorie')
        stock_filter = self.request.GET.get('stock')
        
        if search_query:
            queryset = queryset.filter(
                Q(reference__icontains=search_query) |
                Q(nom__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        
        if categorie_filter:
            queryset = queryset.filter(categorie_id=categorie_filter)
            
        if stock_filter == 'low':
            queryset = queryset.filter(stock_actuel__lte=F('stock_minimum'))
        elif stock_filter == 'out':
            queryset = queryset.filter(stock_actuel=0)
            
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = CategorieProduit.objects.all()
        return context

class ProduitCreateView(CreateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'core/produit_form.html'
    success_url = reverse_lazy('produit_list')

class ProduitUpdateView(UpdateView):
    model = Produit
    form_class = ProduitForm
    template_name = 'core/produit_form.html'
    success_url = reverse_lazy('produit_list')

class ProduitDeleteView(DeleteView):
    model = Produit
    template_name = 'core/produit_confirm_delete.html'
    success_url = reverse_lazy('produit_list')

# Vues pour les Catégories de produits
class CategorieProduitListView(ListView):
    model = CategorieProduit
    template_name = 'core/categorie_list.html'
    context_object_name = 'categories'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('q')
        if search_query:
            queryset = queryset.filter(
                Q(nom__icontains=search_query) |
                Q(description__icontains=search_query)
            )
        return queryset

class CategorieProduitCreateView(CreateView):
    model = CategorieProduit
    form_class = CategorieProduitForm
    template_name = 'core/categorie_form.html'
    success_url = reverse_lazy('categorie_list')

class CategorieProduitUpdateView(UpdateView):
    model = CategorieProduit
    form_class = CategorieProduitForm
    template_name = 'core/categorie_form.html'
    success_url = reverse_lazy('categorie_list')

class CategorieProduitDeleteView(DeleteView):
    model = CategorieProduit
    template_name = 'core/categorie_confirm_delete.html'
    success_url = reverse_lazy('categorie_list')

# Vues d'authentification
class SignUpView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'core/signup.html'
    success_url = reverse_lazy('home')

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return response

class CustomLoginView(LoginView):
    template_name = 'core/login.html'

class CustomLogoutView(LogoutView):
    template_name = 'core/logged_out.html'

# Vue d'accueil avec statistiques
def home(request):
    context = {
        'achats_count': Achat.objects.count(),
        'ventes_count': Vente.objects.count(),
        'employes_count': Employe.objects.count(),
        'clients_count': Client.objects.count(),
        'fournisseurs_count': Fournisseur.objects.count(),
        'produits_count': Produit.objects.count(),
        'categories_count': CategorieProduit.objects.count(),
        'conges_attente_count': Conge.objects.filter(statut='en_attente').count(),
        'produits_stock_faible': Produit.objects.filter(stock_actuel__lte=F('stock_minimum')).count(),
        'clients_actifs': Client.objects.filter(actif=True).count(),
        'fournisseurs_actifs': Fournisseur.objects.filter(actif=True).count(),
    }
    return render(request, 'core/home.html', context)

# Vue de tableau de bord
def dashboard(request):
    # Derniers éléments pour le dashboard
    derniers_achats = Achat.objects.all().order_by('-date_creation')[:5]
    dernieres_ventes = Vente.objects.all().order_by('-date_creation')[:5]
    derniers_conges = Conge.objects.all().order_by('-date_demande')[:5]
    produits_stock_faible = Produit.objects.filter(stock_actuel__lte=F('stock_minimum'))[:5]
    
    context = {
        'derniers_achats': derniers_achats,
        'dernieres_ventes': dernieres_ventes,
        'derniers_conges': derniers_conges,
        'produits_stock_faible': produits_stock_faible,
    }
    return render(request, 'core/dashboard.html', context)

def deconnexion(request):
    logout(request)
    request.session.flush()  # Nettoie la session
    return redirect('login')


