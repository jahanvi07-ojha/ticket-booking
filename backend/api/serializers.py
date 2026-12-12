"""Request validation."""
from rest_framework import serializers


class CredentialsSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(min_length=8, max_length=128, trim_whitespace=False)
    def validate_email(self, email):
        return email.lower()


class EventSerializer(serializers.Serializer):
    code = serializers.CharField(max_length=30)
    name = serializers.CharField(max_length=120)
    venue = serializers.CharField(max_length=120)
    category = serializers.ChoiceField(["concert", "conference", "sports", "theatre"])
    starts_at = serializers.DateTimeField()
    price = serializers.FloatField(min_value=0)
    seats = serializers.IntegerField(min_value=0)
    image_url = serializers.CharField(max_length=500, required=False, allow_blank=True)

    def validate_code(self, code):
        return code.upper()


class SearchSerializer(serializers.Serializer):
    name = serializers.CharField(required=False)
    venue = serializers.CharField(required=False)
    category = serializers.CharField(required=False)
    date_from = serializers.DateTimeField(required=False)
    date_to = serializers.DateTimeField(required=False)
    min_price = serializers.FloatField(required=False)
    max_price = serializers.FloatField(required=False)
    page = serializers.IntegerField(min_value=1, default=1)
    page_size = serializers.IntegerField(min_value=1, max_value=50, default=12)

    def validate_category(self, category):
        category = category.lower()
        if category not in ["concert", "conference", "sports", "theatre"]:
            raise serializers.ValidationError("Unknown category.")
        return category

    def validate(self, data):
        for low, high in (("min_price", "max_price"), ("date_from", "date_to")):
            if low in data and high in data and data[low] > data[high]:
                raise serializers.ValidationError(f"{low} cannot be greater than {high}.")
        return data


def validated(serializer_class, data):
    serializer = serializer_class(data=data)
    serializer.is_valid(raise_exception=True)
    return dict(serializer.validated_data)
