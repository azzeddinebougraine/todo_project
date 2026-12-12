from django.test import TestCase

from .models import Tache


class TacheTests(TestCase):
    def test_cycle_complet(self):
        self.client.post("/", {"titre": "Réviser"})
        tache = Tache.objects.get()
        self.client.post(f"/{tache.pk}/basculer/")
        tache.refresh_from_db()
        self.assertTrue(tache.terminee)
        self.assertContains(self.client.get("/"), "Réviser")
        self.client.post(f"/{tache.pk}/supprimer/")
        self.assertFalse(Tache.objects.exists())

    def test_filtres(self):
        Tache.objects.create(titre="A faire")
        Tache.objects.create(titre="Fini", terminee=True)
        en_cours = self.client.get("/", {"filtre": "en-cours"})
        self.assertContains(en_cours, "A faire")
        self.assertNotContains(en_cours, "Fini")
        terminees = self.client.get("/", {"filtre": "terminees"})
        self.assertContains(terminees, "Fini")
        self.assertNotContains(terminees, "A faire")

    def test_titre_vide_ignore(self):
        self.client.post("/", {"titre": "   "})
        self.assertFalse(Tache.objects.exists())
