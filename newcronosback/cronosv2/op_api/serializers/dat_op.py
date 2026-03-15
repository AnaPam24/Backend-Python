from rest_framework import serializers
from rest_framework_mongoengine.serializers import DocumentSerializer, DynamicDocumentSerializer
from ..models import DatOp
import datetime


class DatOpGetSerializer(DocumentSerializer):
    """

    """
    _id = serializers.CharField()
    gap = serializers.CharField(default=None)
    folio = serializers.CharField(default=None)
    distributor_id = serializers.CharField(default=None)
    date_gap = serializers.DateTimeField(default=datetime.datetime.now)
    date_production = serializers.DateTimeField(default=datetime.datetime.now)
    date_deliver = serializers.DateTimeField(default=datetime.datetime.now)
    date_print = serializers.DateTimeField(default=datetime.datetime.now)
    client = serializers.CharField(default=None)
    advisor = serializers.CharField(default=None)
    type = serializers.CharField(default=None)
    color = serializers.CharField(default=None)
    status = serializers.CharField(default=None)
    op_id = serializers.IntegerField(default=None)
    in_use = serializers.IntegerField(default=None)
    finish = serializers.IntegerField(default=None)
    parcel = serializers.CharField(default=None)
    has_parcialities = serializers.IntegerField(default=None)
    printed = serializers.IntegerField(default=None)
    obs_to_op = serializers.CharField(default=None)
    current_op_in_gap = serializers.CharField(default=None)
    production_aproval_status = serializers.CharField(default=None)
    production_apoval_who = serializers.CharField(default=None)
    cancel_motive = serializers.CharField(default=None)
    all_ops_in_gap = serializers.CharField(default=None)
    data = serializers.ListField()
    types_inside_gap = serializers.ListField()
    rel_vano = serializers.ListField()
    rel_cassette = serializers.ListField()
    log = serializers.ListField()
    materials_needed = serializers.ListField()

    class Meta:
        model = DatOp
        exclude = ['auto_id_0']

