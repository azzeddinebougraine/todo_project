from django.db import models


class Tache(models.Model):
    titre = models.CharField("titre", max_length=200)
    terminee = models.BooleanField("terminée", default=False)
    cree_le = models.DateTimeField("créée le", auto_now_add=True)

    class Meta:
        ordering = ["terminee", "-cree_le"]
        verbose_name = "tâche"
        verbose_name_plural = "tâches"

    def __str__(self):
        return self.titre
