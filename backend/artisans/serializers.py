
from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Artisan, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "icon"]

class ArtisanSerializer(serializers.ModelSerializer):
    user_email = serializers.ReadOnlyField(source='user.email')
    metiers = CategorySerializer(many=True, read_only=True)

    class Meta:
        model = Artisan
        fields = [
            "id",
            "user_email",
            "display_name",
            "slug",
            "metiers",
            "ville",
            "adresse",
            "whatsapp_number",
            "bio",
            "photo_url",
            "rating_avg",
            "rating_count",
            "is_active",
            "created_at",
        ]
        read_only_fields = (
            "slug",
            "rating_avg",
            "rating_count",
            "is_active",
            "created_at",
        )

class RegisterArtisanSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(write_only=True)
    password = serializers.CharField(write_only=True)
    display_name = serializers.CharField(write_only=True)
    whatsapp_number = serializers.CharField(write_only=True)
    ville = serializers.CharField(write_only=True)

    class Meta:
        model = Artisan
        fields = (
            "email",
            "password",
            "display_name",
            "whatsapp_number",
            "ville",
        )

    def create(self, validated_data):
        email = validated_data.pop("email")
        password = validated_data.pop("password")
        display_name = validated_data.pop("display_name")
        whatsapp_number = validated_data.pop("whatsapp_number")
        ville = validated_data.pop("ville")

        user = User.objects.create_user(username=email, email=email, password=password)
        artisan = Artisan.objects.create(
            user=user,
            display_name=display_name,
            slug=display_name.lower().replace(" ", "-"), # Simple slug generation
            whatsapp_number=whatsapp_number,
            ville=ville,
        )
        return artisan



