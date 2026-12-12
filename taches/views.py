from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Tache

FILTRES = {
    "toutes": "Toutes",
    "en-cours": "En cours",
    "terminees": "Terminées",
}


def liste_taches(request):
    if request.method == "POST":
        titre = request.POST.get("titre", "").strip()
        if titre:
            Tache.objects.create(titre=titre[:200])
        return redirect("liste_taches")

    filtre = request.GET.get("filtre", "toutes")
    if filtre not in FILTRES:
        filtre = "toutes"

    taches = Tache.objects.all()
    if filtre == "en-cours":
        taches = taches.filter(terminee=False)
    elif filtre == "terminees":
        taches = taches.filter(terminee=True)

    contexte = {
        "taches": taches,
        "filtre": filtre,
        "filtres": FILTRES,
        "total": Tache.objects.count(),
        "restantes": Tache.objects.filter(terminee=False).count(),
    }
    return render(request, "taches/liste.html", contexte)


@require_POST
def basculer_tache(request, pk):
    tache = get_object_or_404(Tache, pk=pk)
    tache.terminee = not tache.terminee
    tache.save(update_fields=["terminee"])
    return redirect("liste_taches")


@require_POST
def supprimer_tache(request, pk):
    get_object_or_404(Tache, pk=pk).delete()
    return redirect("liste_taches")
