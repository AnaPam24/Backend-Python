from rest_framework import serializers
from rest_framework_mongoengine.serializers import DocumentSerializer, DynamicDocumentSerializer
from ..models import TmpExportSae
import datetime
from rest_framework.validators import UniqueValidator


class TmpExportSaeGetSerializer(DynamicDocumentSerializer):
    """

    """
    order_mongo_id = serializers.CharField(required=True,
                                           validators=[UniqueValidator(queryset=TmpExportSae.objects.all())])
    gap = serializers.CharField(required=True, allow_blank=False, allow_null=False)
    rfc = serializers.ListField(required=False, allow_null=False, allow_empty=True)
    sae_client_id = serializers.ListField(default=[])
    folio = serializers.CharField(allow_blank=True, allow_null=True, required=False)
    op_id = serializers.ListField(required=True)
    date = serializers.DateTimeField(default=datetime.datetime.now)
    expiration_date = serializers.DateTimeField(default=datetime.datetime.now)
    client_id = serializers.CharField()
    client_name = serializers.CharField()
    parts = serializers.DictField(required=True)
    subtotal = serializers.DecimalField(min_value=0, max_digits=15, decimal_places=4)
    iva = serializers.DecimalField(min_value=0, max_digits=15, decimal_places=4)
    total = serializers.DecimalField(min_value=0, max_digits=15, decimal_places=4)
    payment_method = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)
    account_number = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)
    op_comment = serializers.CharField(default=None)
    comment = serializers.CharField(default=None)
    invoiced_at = serializers.DateTimeField(default=datetime.datetime.now, required=False, allow_null=True)
    gap_date = serializers.DateTimeField(default=datetime.datetime.now)
    production_date = serializers.DateTimeField(default=datetime.datetime.now)
    deliver_date = serializers.DateTimeField(default=datetime.datetime.now)
    created_at = serializers.DateTimeField(default=datetime.datetime.now)
    updated_at = serializers.DateTimeField(default=datetime.datetime.now)
    client_search_string = serializers.CharField(default=None)
    order_file = serializers.CharField(default=None)
    purchase_order = serializers.CharField(default=None)
    exported = serializers.BooleanField(default=False, required=False, allow_null=True)
    corrected_pdf_info = serializers.BooleanField(default=False)
    gabin_provider_id = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)

    class Meta:
        model = TmpExportSae


class TmpExportSaePutSerializer(DynamicDocumentSerializer):
    """

    """
    order_mongo_id = serializers.CharField(required=False,
                                           validators=[UniqueValidator(queryset=TmpExportSae.objects.all())])
    gap = serializers.CharField(required=False)
    rfc = serializers.ListField(required=False)
    sae_client_id = serializers.ListField(required=False)
    folio = serializers.CharField(required=False)
    op_id = serializers.ListField(required=False)
    date = serializers.DateTimeField(default=datetime.datetime.now)
    expiration_date = serializers.DateTimeField(default=datetime.datetime.now)
    client_id = serializers.CharField(required=False)
    client_name = serializers.CharField(required=False)
    parts = serializers.DictField(required=False)
    subtotal = serializers.DecimalField(required=False, min_value=0, max_digits=15, decimal_places=4)
    iva = serializers.DecimalField(required=False, min_value=0, max_digits=15, decimal_places=4)
    total = serializers.DecimalField(required=False, min_value=0, max_digits=15, decimal_places=4)
    payment_method = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)
    account_number = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)
    op_comment = serializers.CharField(default=None)
    comment = serializers.CharField(default=None)
    invoiced_at = serializers.DateTimeField(default=datetime.datetime.now, required=False, allow_null=True)
    gap_date = serializers.DateTimeField(default=datetime.datetime.now)
    production_date = serializers.DateTimeField(default=datetime.datetime.now)
    deliver_date = serializers.DateTimeField(default=datetime.datetime.now)
    created_at = serializers.DateTimeField(default=datetime.datetime.now)
    updated_at = serializers.DateTimeField(default=datetime.datetime.now)
    client_search_string = serializers.CharField(default=None)
    order_file = serializers.CharField(default=None)
    purchase_order = serializers.CharField(default=None)
    exported = serializers.BooleanField(default=False, required=False, allow_null=True)
    corrected_pdf_info = serializers.BooleanField(default=False)
    gabin_provider_id = serializers.CharField(default=None, required=False, allow_null=True, allow_blank=True)

    class Meta:
        model = TmpExportSae

