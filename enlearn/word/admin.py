from django.contrib import admin
from .models import Word


# Register your models here.

@admin.register(Word)
class WordModelAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'synonymus_list']

    def synonymus_list(self, obj):
        return ", ".join(map(str, obj.synonyms.all()))
