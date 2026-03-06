from django.contrib.postgres.fields import ArrayField
from django.db import models


# Create your models here.
class Word(models.Model):
    title = models.CharField(max_length=120)
    short_description = models.CharField(max_length=1000, blank=True, null=True),

    class Meta:
        ordering = [
            'title',
        ]

    def __str__(self):
        return self.title
    

class Description(models.Model):
    word = models.ForeignKey(Word, on_delete=models.CASCADE)
     
