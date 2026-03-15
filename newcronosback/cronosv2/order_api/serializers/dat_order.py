from rest_framework import serializers
from rest_framework_mongoengine.serializers import DocumentSerializer
from ..models import DatOrders


class DatOrderGetSerializer(DocumentSerializer):
    """

    """
    _id = serializers.CharField()
    pt = serializers.ListField(default=[])
    quotation = serializers.IntegerField(default=0)
    a = serializers.DictField(default={})
    d = serializers.DictField(default={})
    boxes = serializers.ListField(default=[])
    pay = serializers.ListField(default=[])
    aprovements = serializers.DictField(default={})
    log = serializers.ListField(default=[])
    materials_needed = serializers.ListField(default=[])
    materials_obs = serializers.CharField(default=None)
    val_warehouse_obs = serializers.CharField(default=None)
    obs_planning = serializers.CharField(default=None)
    obs_to_op = serializers.CharField(default=None)
    seller_id = serializers.CharField(default=None)
    obs_to_material_calc = serializers.CharField(default=None)
    production_aproval_status = serializers.CharField(default=None)
    production_aproval_who = serializers.CharField(default=None)
    obs_production_val = serializers.CharField(default=None)
    vano = serializers.ListField(default=[])
    cassette = serializers.ListField(default=[])
    midsupport = serializers.ListField(default=[])
    ops = serializers.ListField(default=[])
    prefabric_order = serializers.IntegerField(default=0)
    materials_needed_print = serializers.IntegerField(default=0)

    class Meta:
        model = DatOrders
        exclude = ['auto_id_0']

