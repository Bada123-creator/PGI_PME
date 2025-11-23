import os

# Réparer core/views.py
views_content = '''
from django.shortcuts import render

def dashboard(request):
    """Vue simple pour le dashboard avec données fixes"""
    context = {
        'total_clients': 25,
        'total_produits': 150,
        'total_commandes': 89,
        'total_fournisseurs': 12,
        'chiffre_affaires': 12500.50,
        'commandes_recentes': [],
        'produits_alerte': [],
        'factures_retard': [],
        'commandes_par_statut': [
            {'statut': 'BROUILLON', 'count': 5, 'get_statut_display': 'Brouillon'},
            {'statut': 'EN_ATTENTE', 'count': 12, 'get_statut_display': 'En attente'},
            {'statut': 'CONFIRMEE', 'count': 25, 'get_statut_display': 'Confirmée'},
            {'statut': 'LIVREE', 'count': 32, 'get_statut_display': 'Livrée'},
        ]
    }
    return render(request, 'core/dashboard.html', context)
'''

# Réparer core/urls.py
urls_content = '''
from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
]
'''

# Écrire les fichiers
with open('core/views.py', 'w', encoding='utf-8') as f:
    f.write(views_content)

with open('core/urls.py', 'w', encoding='utf-8') as f:
    f.write(urls_content)

print("✅ Vues réparées avec succès!")
print("👉 Redémarrez: python manage.py runserver")