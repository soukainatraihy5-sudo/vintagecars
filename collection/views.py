from django.shortcuts import render, redirect, get_object_or_404
from .models import Vehicule
from django.db.models import Sum
from .forms import VehiculeForm, EvenementFormSet, InterventionForm
from django.contrib import messages


def liste_vehicules(request):
    if request.method == 'POST':
        vehicule_id = request.POST.get('vehicule_id')
        vehicule = get_object_or_404(Vehicule, id=vehicule_id)
        form = InterventionForm(request.POST)
        if form.is_valid():
            intervention = form.save(commit=False)
            intervention.vehicule = vehicule
            intervention.save()
            messages.success(request, f'Intervention ajoutée pour {vehicule.modele} !')
        else:
            messages.error(request, 'Erreur dans le formulaire. Vérifiez les champs.')
        return redirect('liste_vehicules')

    vehicules = Vehicule.objects.all()

    modele = request.GET.get('modele')
    if modele:
        vehicules = vehicules.filter(modele__icontains=modele)

    statut = request.GET.get('statut')
    if statut:
        vehicules = vehicules.filter(statut=statut)

    nationalite = request.GET.get('nationalite')
    if nationalite:
        vehicules = vehicules.filter(marque__pays_origine__icontains=nationalite)

    decennie = request.GET.get('decennie')
    if decennie:
        try:
            debut = int(decennie)
            vehicules = vehicules.filter(annee__gte=debut, annee__lt=debut + 10)
        except ValueError:
            pass

    for v in vehicules:
        total = v.interventions.aggregate(Sum('cout'))['cout__sum'] or 0
        v.cout_total = total

    intervention_form = InterventionForm()

    return render(request, 'collection/liste.html', {
        'vehicules': vehicules,
        'modele': modele or '',
        'statut': statut or '',
        'nationalite': nationalite or '',
        'decennie': decennie or '',
        'intervention_form': intervention_form,
    })


def ajouter_vehicule(request):
    if request.method == 'POST':
        form = VehiculeForm(request.POST)
        formset = EvenementFormSet(request.POST)

        if form.is_valid() and formset.is_valid():
            vehicule = form.save()
            formset.instance = vehicule
            formset.save()
            return redirect('liste_vehicules')
    else:
        form = VehiculeForm()
        formset = EvenementFormSet()

    return render(request, 'collection/ajouter_vehicule.html', {
        'form': form,
        'formset': formset
    })


def supprimer_vehicule(request, id):
    vehicule = get_object_or_404(Vehicule, id=id)
    vehicule.delete()
    messages.success(request, f'Tomobil {vehicule.modele} tmshat b-najah!')
    return redirect('liste_vehicules')


def home(request):
    return render(request, 'collection/home.html')
