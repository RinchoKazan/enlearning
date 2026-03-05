from django.shortcuts import render, get_object_or_404
from .models import WordModel

# Create your views here.
def word_detail(request, pk: int):
    word = get_object_or_404(
        WordModel.objects.prefetch_related("synonyms"),
        pk=pk
    )
    return render(request, "word/word_detail.html", {"word": word})