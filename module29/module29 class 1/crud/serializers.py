from .models import Author, Book
from rest_framework import serializers

class AuthorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = "__all__"

class BookSerializer(serializers.ModelSerializer):
    # akahne validate kortese j kono book er author author table chara kew hote parbe na 
    author = serializers.PrimaryKeyRelatedField(
        queryset =Author.objects.all()
    )
    class Meta:
        model = Book
        fields = "__all__"

