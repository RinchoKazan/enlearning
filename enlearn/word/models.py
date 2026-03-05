from django.contrib.postgres.fields import ArrayField
from django.db import models


# Create your models here.
class WordModel(models.Model):
    title = models.CharField(max_length=120)
    description = ArrayField(
        models.CharField(max_length=500),
    )
    synonyms = models.ManyToManyField('self', blank=True)
    sound = models.FileField(blank=True)
    examples = ArrayField(
        models.CharField(max_length=500),
    )

    class Meta:
        ordering = [
            'title',
        ]

    def __str__(self):
        return self.title
