from rest_framework import serializers
from watchlist_app.models import MovieList, Reviews

class ReviewSerializer(serializers.ModelSerializer):
   
    class Meta:
        model = Reviews
        fields = '__all__'
class MovieListSerializer(serializers.ModelSerializer):
    #https://www.django-rest-framework.org/api-guide/relations/ 
    #shob gulah kaj e ai link theke kora hoise  
    reviews = ReviewSerializer(many=True, read_only=True)

    # akahne ami jodi reviews er shob data ak sthe na dekhe just nam ta dekhte chai
    # tahole stringrelatedfield ai command ta chalabo 
    #reviews = serializers.StringRelatedField(many=True)

    # akahne ami jodi reviews er shob data ak sthe na dekhe just primarykey ta dekhte chai
    # tahole stringrelatedfield ai command ta chalabo 
    #reviews = serializers.PrimaryKeyRelatedField(many=True, read_only=True)

    # akahne ami jodi reviews er shob data ak sthe na dekhe just hyperlink ta dekhte chai
    # tahole HyperlinkedRelatedField ai command ta chalabo r view_name = 'review_detail' aita hocche ulr er nam j field ase oita 
    # reviews = serializers.HyperlinkedRelatedField( many=True, read_only=True, view_name='review_detail')
    class Meta:
        model = MovieList
        
        fields = '__all__'
