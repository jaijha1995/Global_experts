from rest_framework import serializers
from .models import authorwork


class authorworkSerializer(serializers.ModelSerializer):
    class meta:
        db_table = authorwork