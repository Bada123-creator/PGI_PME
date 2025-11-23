from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser

# Modèle utilisateur personnalisé
class CustomUser(AbstractUser):
    telephone = models.CharField(max_length=20, blank=True)
    
    def __str__(self):
        return self.username

# Modèle Employé
class Employe(models.Model):
    POSTE_CHOICES = [
        ('directeur', 'Directeur'),
        ('manager', 'Manager'),
        ('commercial', 'Commercial'),
        ('comptable', 'Comptable'),
        ('secretaire', 'Secrétaire'),
        ('technicien', 'Technicien'),
        ('autre', 'Autre'),
    ]
    
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
        ('congé', 'En congé'),
        ('maladie', 'En arrêt maladie'),
    ]

    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    poste = models.CharField(max_length=50, choices=POSTE_CHOICES, default='autre')
    date_embauche = models.DateField(default=timezone.now)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='actif')
    jours_conge_restants = models.IntegerField(default=25)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Employé"
        verbose_name_plural = "Employés"
        ordering = ['nom', 'prenom']

    def nom_complet(self):
        return f"{self.prenom} {self.nom}"

    def __str__(self):
        return self.nom_complet()

# Modèle Fournisseur
class Fournisseur(models.Model):
    TYPE_FOURNISSEUR_CHOICES = [
        ('matieres_premieres', 'Matières premières'),
        ('equipement', 'Équipement'),
        ('services', 'Services'),
        ('divers', 'Divers'),
    ]

    nom = models.CharField(max_length=200)
    contact = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    type_fournisseur = models.CharField(max_length=50, choices=TYPE_FOURNISSEUR_CHOICES, default='divers')
    notes = models.TextField(blank=True)
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Fournisseur"
        verbose_name_plural = "Fournisseurs"
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} - {self.contact}"

# Modèle Client
class Client(models.Model):
    TYPE_CLIENT_CHOICES = [
        ('particulier', 'Particulier'),
        ('entreprise', 'Entreprise'),
        ('revendeur', 'Revendeur'),
        ('administration', 'Administration'),
    ]

    nom = models.CharField(max_length=200)
    contact = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20)
    adresse = models.TextField()
    type_client = models.CharField(max_length=50, choices=TYPE_CLIENT_CHOICES, default='particulier')
    notes = models.TextField(blank=True)
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Client"
        verbose_name_plural = "Clients"
        ordering = ['nom']

    def __str__(self):
        return f"{self.nom} - {self.contact}"

# Modèle Catégorie de Produit
class CategorieProduit(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name = "Catégorie de produit"
        verbose_name_plural = "Catégories de produits"

    def __str__(self):
        return self.nom

# Modèle Produit
class Produit(models.Model):
    UNITE_CHOICES = [
        ('unite', 'Unité'),
        ('kg', 'Kilogramme'),
        ('g', 'Gramme'),
        ('l', 'Litre'),
        ('ml', 'Millilitre'),
        ('m', 'Mètre'),
        ('cm', 'Centimètre'),
        ('lot', 'Lot'),
    ]

    reference = models.CharField(max_length=50, unique=True)
    nom = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(CategorieProduit, on_delete=models.SET_NULL, null=True, blank=True)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.SET_NULL, null=True, blank=True)
    prix_achat = models.DecimalField(max_digits=10, decimal_places=2)
    prix_vente = models.DecimalField(max_digits=10, decimal_places=2)
    stock_actuel = models.IntegerField(default=0)
    stock_minimum = models.IntegerField(default=0)
    unite = models.CharField(max_length=20, choices=UNITE_CHOICES, default='unite')
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Produit"
        verbose_name_plural = "Produits"
        ordering = ['nom']

    def __str__(self):
        return f"{self.reference} - {self.nom}"

    @property
    def marge(self):
        return self.prix_vente - self.prix_achat

    @property
    def besoin_commande(self):
        return self.stock_actuel <= self.stock_minimum

# Modèle Achat
class Achat(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('commande', 'Commandé'),
        ('recu', 'Reçu'),
        ('annule', 'Annulé'),
    ]

    reference = models.CharField(max_length=50, unique=True)
    fournisseur = models.ForeignKey(Fournisseur, on_delete=models.CASCADE)
    date_commande = models.DateField(default=timezone.now)
    date_reception = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='brouillon')
    montant_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Achat"
        verbose_name_plural = "Achats"
        ordering = ['-date_commande']

    def __str__(self):
        return f"{self.reference} - {self.fournisseur.nom}"

# Modèle Ligne d'Achat
class LigneAchat(models.Model):
    achat = models.ForeignKey(Achat, on_delete=models.CASCADE, related_name='lignes')
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.IntegerField()
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)
    total_ligne = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Ligne d'achat"
        verbose_name_plural = "Lignes d'achat"

    def save(self, *args, **kwargs):
        self.total_ligne = self.quantite * self.prix_unitaire
        super().save(*args, **kwargs)

# Modèle Vente
class Vente(models.Model):
    STATUT_CHOICES = [
        ('brouillon', 'Brouillon'),
        ('confirme', 'Confirmé'),
        ('livre', 'Livré'),
        ('facture', 'Facturé'),
        ('annule', 'Annulé'),
    ]

    reference = models.CharField(max_length=50, unique=True)
    client = models.ForeignKey(Client, on_delete=models.CASCADE)
    date_vente = models.DateField(default=timezone.now)
    date_livraison = models.DateField(null=True, blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='brouillon')
    montant_total = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    notes = models.TextField(blank=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Vente"
        verbose_name_plural = "Ventes"
        ordering = ['-date_vente']

    def __str__(self):
        return f"{self.reference} - {self.client.nom}"

# Modèle Ligne de Vente
class LigneVente(models.Model):
    vente = models.ForeignKey(Vente, on_delete=models.CASCADE, related_name='lignes')
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.IntegerField()
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)
    total_ligne = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Ligne de vente"
        verbose_name_plural = "Lignes de vente"

    def save(self, *args, **kwargs):
        self.total_ligne = self.quantite * self.prix_unitaire
        super().save(*args, **kwargs)

# Modèle Congé
class Conge(models.Model):
    TYPE_CONGE_CHOICES = [
        ('annuel', 'Congé annuel'),
        ('maladie', 'Congé maladie'),
        ('maternite', 'Congé maternité'),
        ('paternite', 'Congé paternité'),
        ('exceptionnel', 'Congé exceptionnel'),
        ('sans_solde', 'Congé sans solde'),
    ]

    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('approuve', 'Approuvé'),
        ('refuse', 'Refusé'),
    ]

    employe = models.ForeignKey(Employe, on_delete=models.CASCADE, related_name='conges')
    type_conge = models.CharField(max_length=20, choices=TYPE_CONGE_CHOICES, default='annuel')
    date_debut = models.DateField()
    date_fin = models.DateField()
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    motif = models.TextField(blank=True)
    date_demande = models.DateTimeField(auto_now_add=True)
    date_traitement = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = "Congé"
        verbose_name_plural = "Congés"
        ordering = ['-date_demande']

    def __str__(self):
        return f"Congé de {self.employe.nom_complet()} - {self.get_type_conge_display()}"

    @property
    def duree(self):
        if self.date_debut and self.date_fin:
            delta = self.date_fin - self.date_debut
            return delta.days + 1
        return 0
    





    
