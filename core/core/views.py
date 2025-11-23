from django.shortcuts import render

def dashboard(request):
    """Vue ultra-simple pour le dashboard"""
    context = {
        'total_clients': 25,
        'total_produits': 150,
        'total_commandes': 89,
        'chiffre_affaires': 12500.50,
        'commandes_par_statut': [
            {'statut': 'BROUILLON', 'count': 5, 'get_statut_display': 'Brouillon'},
            {'statut': 'EN_ATTENTE', 'count': 12, 'get_statut_display': 'En attente'},
            {'statut': 'CONFIRMEE', 'count': 25, 'get_statut_display': 'Confirmée'},
            {'statut': 'LIVREE', 'count': 32, 'get_statut_display': 'Livrée'},
        ]
    }
    return render(request, 'core/dashboard.html', context)