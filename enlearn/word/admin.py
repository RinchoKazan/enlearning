from django.contrib import admin
from .models import WordModel


# Register your models here.

@admin.register(WordModel)
class WordModelAdmin(admin.ModelAdmin):
    list_display = ['title', 'description', 'synonymus_list']

    def synonymus_list(self, obj):
        return ", ".join(map(str, obj.synonyms.all()))
