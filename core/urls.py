# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    # Page d'accueil
    path('', views.home, name='home'),
    
    # URLs pour les Achats
    path('achats/', views.AchatListView.as_view(), name='achat_list'),
    path('achats/ajouter/', views.AchatCreateView.as_view(), name='achat_create'),
    path('achats/<int:pk>/modifier/', views.AchatUpdateView.as_view(), name='achat_update'),
    path('achats/<int:pk>/supprimer/', views.AchatDeleteView.as_view(), name='achat_delete'),
    
    # URLs pour les Ventes
    path('ventes/', views.VenteListView.as_view(), name='vente_list'),
    path('ventes/ajouter/', views.VenteCreateView.as_view(), name='vente_create'),
    path('ventes/<int:pk>/modifier/', views.VenteUpdateView.as_view(), name='vente_update'),
    path('ventes/<int:pk>/supprimer/', views.VenteDeleteView.as_view(), name='vente_delete'),
    
    # URLs pour les Congés
    path('conges/', views.CongeListView.as_view(), name='conge_list'),
    path('conges/ajouter/', views.CongeCreateView.as_view(), name='conge_create'),
    path('conges/<int:pk>/modifier/', views.CongeUpdateView.as_view(), name='conge_update'),
    path('conges/<int:pk>/supprimer/', views.CongeDeleteView.as_view(), name='conge_delete'),
    path('conges/<int:pk>/approuver/', views.conge_approve, name='conge_approve'),
    path('conges/<int:pk>/refuser/', views.conge_reject, name='conge_reject'),
    
    # URLs pour les Employés
    path('employes/', views.EmployeListView.as_view(), name='employe_list'),
    path('employes/ajouter/', views.EmployeCreateView.as_view(), name='employe_create'),
    path('employes/<int:pk>/modifier/', views.EmployeUpdateView.as_view(), name='employe_update'),
    path('employes/<int:pk>/supprimer/', views.EmployeDeleteView.as_view(), name='employe_delete'),
    
    # URLs d'authentification
    path('accounts/signup/', views.SignUpView.as_view(), name='signup'),
    path('accounts/login/', views.CustomLoginView.as_view(), name='login'),
    path('accounts/logout/', views.CustomLogoutView.as_view(), name='logout'),



    # URLs pour les Clients
path('clients/', views.ClientListView.as_view(), name='client_list'),
path('clients/ajouter/', views.ClientCreateView.as_view(), name='client_create'),
path('clients/<int:pk>/modifier/', views.ClientUpdateView.as_view(), name='client_update'),
path('clients/<int:pk>/supprimer/', views.ClientDeleteView.as_view(), name='client_delete'),

# URLs pour les Fournisseurs
path('fournisseurs/', views.FournisseurListView.as_view(), name='fournisseur_list'),
path('fournisseurs/ajouter/', views.FournisseurCreateView.as_view(), name='fournisseur_create'),
path('fournisseurs/<int:pk>/modifier/', views.FournisseurUpdateView.as_view(), name='fournisseur_update'),
path('fournisseurs/<int:pk>/supprimer/', views.FournisseurDeleteView.as_view(), name='fournisseur_delete'),

# URLs pour les Produits
path('produits/', views.ProduitListView.as_view(), name='produit_list'),
path('produits/ajouter/', views.ProduitCreateView.as_view(), name='produit_create'),
path('produits/<int:pk>/modifier/', views.ProduitUpdateView.as_view(), name='produit_update'),
path('produits/<int:pk>/supprimer/', views.ProduitDeleteView.as_view(), name='produit_delete'),

# URLs pour les Catégories
path('categories/', views.CategorieProduitListView.as_view(), name='categorie_list'),
path('categories/ajouter/', views.CategorieProduitCreateView.as_view(), name='categorie_create'),
path('categories/<int:pk>/modifier/', views.CategorieProduitUpdateView.as_view(), name='categorie_update'),
path('categories/<int:pk>/supprimer/', views.CategorieProduitDeleteView.as_view(), name='categorie_delete'),

 # Dans core/urls.py
path('deconnexion/', views.deconnexion, name='logout'),
]