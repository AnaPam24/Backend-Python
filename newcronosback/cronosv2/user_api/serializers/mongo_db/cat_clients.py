from rest_framework import serializers
from rest_framework_mongoengine.serializers import DocumentSerializer
from ...models import CatClients


class CatClientsGetSerializer(DocumentSerializer):
    """
    Serializer for user_type table (transform complex data into Python native data like JSON or XML)
    """

    _id = serializers.CharField()
    name = serializers.CharField(default=None)
    alias = serializers.CharField(default=None)
    email = serializers.CharField(default=None)
    usr = serializers.CharField(default=None)
    type = serializers.CharField(default=None)
    descount = serializers.IntegerField(default=None)
    id_sae = serializers.CharField(default=None)
    just_query = serializers.IntegerField(default=None)
    its_wolken = serializers.IntegerField(default=None)
    its_departamental = serializers.IntegerField(default=None)
    its_seller_account = serializers.IntegerField(default=None)
    active = serializers.BooleanField(default=None)
    pwd = serializers.CharField(default=None)
    pl = serializers.CharField(default=None)
    sys_menu = serializers.DictField(default=None)
    id_autoincrement = serializers.IntegerField(default=None)
    calc_iva_dist = serializers.IntegerField(default=None)
    calc_iva_gabin = serializers.IntegerField(default=None)
    cta_master = serializers.IntegerField(default=None)

    class Meta:
        model = CatClients
        exclude = ['auto_id_0']
