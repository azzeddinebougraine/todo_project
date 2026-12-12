from django.contrib import admin

from .models import Tache

admin.site.site_header = "Gestion des tâches"
admin.site.site_title = "Gestion des tâches"
admin.site.index_title = "Tableau de bord"


@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display = ("titre", "terminee", "cree_le")
    list_filter = ("terminee",)
    list_editable = ("terminee",)
    search_fields = ("titre",)
    date_hierarchy = "cree_le"
    ordering = ("-cree_le",)
