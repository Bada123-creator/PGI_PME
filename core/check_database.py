import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'PGI_PME.settings')
django.setup()

from core.models import *

def check_database():
    print("🔍 Vérification de la base de données...")
    
    # Vérifier les fournisseurs
    fournisseurs = Fournisseur.objects.all()
    print(f"🏭 Fournisseurs: {fournisseurs.count()}")
    for f in fournisseurs:
        print(f"   - {f.nom} (ID: {f.id})")
    
    # Vérifier les catégories
    categories = Categorie.objects.all()
    print(f"📁 Catégories: {categories.count()}")
    
    # Vérifier les produits
    produits = Produit.objects.all()
    print(f"📦 Produits: {produits.count()}")
    
    if fournisseurs.count() == 0:
        print("\n❌ PROBLEME: Aucun fournisseur trouvé!")
        print("👉 Solution: Allez sur /fournisseurs/ et ajoutez au moins un fournisseur")
    else:
        print("\n✅ Base de données OK - Vous pouvez ajouter des produits!")

if __name__ == "__main__":
    check_database()