from django.contrib import admin
from .models import Marque, Vehicule, Intervention, Evenement
from django.db.models import Sum


@admin.register(Marque)
class MarqueAdmin(admin.ModelAdmin):
    list_display = ('nom_marque', 'pays_origine')
    search_fields = ('nom_marque',)


class InterventionInline(admin.TabularInline):
    model = Intervention
    extra = 1


@admin.register(Vehicule)
class VehiculeAdmin(admin.ModelAdmin):
    list_display = (
        'modele',
        'marque',
        'annee',
        'statut',
        'carrosserie',
        'cout_total_restauration'
    )

    list_editable = ('statut',)

    list_filter = ('statut', 'marque', 'carrosserie', 'annee')

    search_fields = ('modele', 'chassis')

    inlines = [InterventionInline]

    def cout_total_restauration(self, obj):
        total = obj.interventions.aggregate(Sum('cout'))['cout__sum'] or 0
        return f"{total} DH"

    cout_total_restauration.short_description = 'Coût total (DH)'


@admin.register(Intervention)
class InterventionAdmin(admin.ModelAdmin):
    list_display = ('type', 'vehicule', 'date', 'cout')
    list_filter = ('date', 'type')


@admin.register(Evenement)
class EvenementAdmin(admin.ModelAdmin):
    list_display = ('nom', 'vehicule', 'type', 'date')
    list_filter = ('type', 'date')
    search_fields = ('nom',)