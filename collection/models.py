from django.db import models

class Marque(models.Model):
    nom_marque = models.CharField(max_length=100)
    pays_origine = models.CharField(max_length=100)
    logo_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.nom_marque


class Vehicule(models.Model):
    STATUT_CHOICES = [
        ('roulant', 'Roulant'),
        ('restauration', 'En restauration'),
        ('exposition', 'Exposition'),
        ('panne', 'En panne'),
    ]

    CARROSSERIE_CHOICES = [
        ('cabriolet', 'Cabriolet'),
        ('coupe', 'Coupé'),
        ('berline', 'Berline'),
    ]

    marque = models.ForeignKey(Marque, on_delete=models.CASCADE)
    modele = models.CharField(max_length=100)
    annee = models.IntegerField()
    chassis = models.CharField(max_length=100, unique=True)

    cylindres = models.IntegerField()
    cylindree = models.IntegerField()
    puissance = models.IntegerField()

    carrosserie = models.CharField(max_length=50, choices=CARROSSERIE_CHOICES)
    statut = models.CharField(max_length=50, choices=STATUT_CHOICES)

    date_controle = models.DateField()

    image = models.URLField(blank=True, null=True)

    class Meta:
        ordering = ['annee']

    def __str__(self):
        return self.modele


class Intervention(models.Model):
    TYPE_CHOICES = [
        ('vidange', 'Vidange'),
        ('carrosserie', 'Carrosserie'),
        ('moteur', 'Moteur'),
    ]

    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name='interventions')
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    date = models.DateField()
    cout = models.FloatField()

    def __str__(self):
        return self.type

class Evenement(models.Model):
    TYPE_CHOICES = [
        ('rallye', 'Rallye'),
        ('concours', "Concours d'élégance"),
    ]

    vehicule = models.ForeignKey(Vehicule, on_delete=models.CASCADE, related_name='evenements')
    nom = models.CharField(max_length=100)
    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    date = models.DateField()

    def __str__(self):
        return self.nom