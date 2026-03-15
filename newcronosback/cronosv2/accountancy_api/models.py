import datetime
from django_mongoengine import DynamicDocument
from mongoengine import StringField, DateTimeField, DecimalField, BooleanField, ListField, DictField
from mongoengine_softdelete.document import SoftDeleteNoCacheDocument


class TmpExportSae(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of tmp_export_sae

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/

    """
    class Meta:
        collection = "tmp_export_sae"
        soft_delete = {'deleted': True}
        strict = False

    order_mongo_id = StringField(blank=False, null=False, verbose_name='OrderMongoId',
                                 help_text='Equivalent to "mongoOpId" in Laravel Model')
    gap = StringField(blank=False, help_text='Equivalent to "gap" in Laravel Model')
    rfc = ListField(blank=True, help_text='Equivalent to "rfc" in Laravel Model')
    sae_client_id = ListField(blank=True, null=True, default=[],
                              help_text='Equivalent to "idcliente_sae" in Laravel Model')
    folio = StringField(max_length=250, blank=True, null=True, default=None,
                        help_text='This is the Sisnet folio')
    op_id = ListField(blank=False, null=False,
                      help_text='Equivalent to "cronosOps" in Laravel Model, all op_api\'s ids for this order')
    date = DateTimeField(default=datetime.datetime.now, editable=False)
    expiration_date = DateTimeField(default=datetime.datetime.now, editable=False)
    client_id = StringField(blank=False, null=False, help_text='This is the mongo client id')
    client_name = StringField(blank=False, null=False,
                              help_text='This is the mongo client name (redundant) with last attribute')
    # parts = StringField(blank=True, null=True, help_text='Equivalent to "partidas" in Laravel Model')
    parts = DictField(blank=True, null=True, help_text='Equivalent to "partidas" in Laravel Model')
    subtotal = DecimalField(min_value=0, precision=3, blank=True, null=True,
                               help_text='Equivalent to "subtotal_op" in Laravel Model')
    iva = DecimalField(min_value=0, precision=3, blank=True, null=True,
                          help_text='Equivalent to "iva_op" in Laravel Model')
    total = DecimalField(min_value=0, precision=3, blank=True, null=True,
                            help_text='Equivalent to "total_op" in Laravel Model')
    payment_method = StringField(blank=True, null=True, default=None,
                                 help_text='Equivalent to "comentario_op" in Laravel Model')
    account_number = StringField(blank=True, null=True, default=None, help_text='Equivalent to "" in Laravel Model')
    op_comment = StringField(blank=True, null=True, default=None,
                             help_text='Equivalent to "comentario_op" in Laravel Model')
    comment = StringField(blank=True, null=True, default=None, help_text='Equivalent to "comentario" in Laravel Model')
    invoiced_at = DateTimeField(default=datetime.datetime.now, editable=True)
    gap_date = DateTimeField(default=datetime.datetime.now, editable=True)
    production_date = DateTimeField(default=datetime.datetime.now, editable=True)
    deliver_date = DateTimeField(default=datetime.datetime.now, editable=True)
    created_at = DateTimeField(default=datetime.datetime.now, editable=False)
    updated_at = DateTimeField(default=datetime.datetime.now, editable=True)
    client_search_string = StringField(blank=True, null=True, default=None,
                                       help_text='Equivalent to "client_search_string" in Laravel Model')
    order_file = StringField(blank=True, null=True, default=None,
                             help_text='Equivalent to "order_file" in Laravel Model')
    purchase_order = StringField(blank=True, null=True, default=None,
                                 help_text='Equivalent to "purchase_order" in Laravel Model')
    exported = BooleanField(require=True, default=False,
                            help_text='Equivalent to "exported_to_clientid_sae" in Laravel Model')
    corrected_pdf_info = BooleanField(require=True, default=False,
                                      help_text='Equivalent to "corrected_pdf_info" in Laravel Model')
    gabin_provider_id = StringField(blank=True, null=True, default=None,
                                    help_text='Equivalent to "gabin_provider_id" in Laravel Model')
    deleted = BooleanField(default=False)


