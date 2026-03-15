import datetime
from django_mongoengine import DynamicDocument, EmbeddedDocument, DynamicEmbeddedDocument
from mongoengine import (StringField, IntField, ListField, EmbeddedDocumentListField,
                         DecimalField, DateTimeField, ObjectIdField, BooleanField)
from mongoengine_softdelete.document import SoftDeleteNoCacheDocument


class NestedDocA(EmbeddedDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    alias = StringField(default=None)
    cp = StringField(default=None)
    state = StringField(default=None)
    city = StringField(default=None)
    settlement = StringField(default=None)
    ext = StringField(default=None)
    int = StringField(default=None)
    street = StringField(default=None)
    between_st = StringField(default=None)
    ref = StringField(default=None)
    custom_address = StringField(default=None)
    validate = StringField(default='n')
    parcel = StringField(default=None)
    id_client = StringField(default=None)
    default = StringField(default='1')
    contact_name = StringField(default=None)
    contact_tel = StringField(default=None)
    contact_tel2 = StringField(default=None)


class NestedGuide(DynamicEmbeddedDocument):
    """
    Description of nested "d"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    name = StringField(default=None)


class NestedDocD(EmbeddedDocument):
    """
    Description of nested "d"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    subtotal = DecimalField(min_value=0, precision=3, blank=True, null=True)
    iva = DecimalField(min_value=0, precision=3, blank=True, null=True)
    total = DecimalField(min_value=0, precision=3, blank=True, null=True)
    pt = IntField(default=1)
    c = IntField(default=0)
    print_fabric = IntField(default=0)
    backorder = StringField(default=None)
    limited_warranty = StringField(default=None)
    distributor_id = StringField(default=None)
    distributor_client = StringField(default=None)
    order_obs = StringField(default=None)
    parcial_deliver = StringField(default=None)
    subtotal_dist = DecimalField(min_value=0, precision=3, blank=True, null=True)
    total_dist = DecimalField(min_value=0, precision=3, blank=True, null=True)
    iva_dist = DecimalField(min_value=0, precision=3, blank=True, null=True)
    date_register = DateTimeField(default=datetime.datetime.now, editable=True)
    client_id = StringField(default=None)
    client_name = StringField(default=None)
    client_alias = StringField(default=None)
    client_usr = StringField(default=None)
    client_descount = DecimalField(min_value=0, precision=3, blank=True, null=True)
    gap = StringField(default=None)
    status = StringField(default=None)
    step = IntField(default=1)
    inner_status = StringField(default=None)
    inner_step = StringField(default=None)
    aclient_name = StringField(default=None)
    deliver_date = StringField(default=None)
    guide = ListField(EmbeddedDocumentListField(NestedGuide))
    its_departamental = IntField(default=0)
    ask_for_backorder = IntField(default=0)
    purchase_order_file = StringField(default=None)
    subtotal_gabin = IntField(default=0)
    iva_gabin = IntField(default=0)
    total_gabin = IntField(default=0)


class NestedDocAprovements(EmbeddedDocument):
    """
    Description of nested aprovements

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    aclients = IntField(default=0)
    aprove_descount = IntField(default=0)
    aprove_production = IntField(default=0)
    validated_wrdpc = IntField(default=0)
    material_caluculations = IntField(default=0)
    validated_material = IntField(default=0)
    purchases = IntField(default=0)
    purchases_missings = IntField(default=0)
    in_backorder = IntField(default=0)
    to_production = IntField(default=0)
    op_generated = IntField(default=0)
    in_production = IntField(default=0)
    financtial_final = IntField(default=0)
    sent_parcial = IntField(default=0)
    sent_finish = IntField(default=0)


class DatOrders(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of dat_order

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    pt = StringField(blank=True, null=True, default=[])
    quotation = IntField(blank=True, null=True, default=0)
    a = ListField(EmbeddedDocumentListField(NestedDocA))
    # Si le dejo el nombre real no funciona :(
    dd = ListField(EmbeddedDocumentListField(NestedDocD))
    boxes = StringField(blank=True, null=True, default=[])
    pay = StringField(blank=True, null=True, default=[])
    aprovements = ListField(EmbeddedDocumentListField(NestedDocAprovements))
    log = StringField(blank=True, null=True, default=[])
    materials_needed = StringField(blank=True, null=True, default=[])
    materials_obs = StringField(default=None)
    val_warehouse_obs = StringField(default=None)
    obs_planning = StringField(default=None)
    obs_to_op = StringField(default=None)
    obs_to_material_calc = StringField(default=None)
    production_aproval_status = StringField(default=None)
    production_aproval_who = StringField(default=None)
    obs_production_val = StringField(default=None)
    seller_id = StringField(default=None)
    vano = StringField(blank=False, null=False, default=[])
    cassette = StringField(blank=False, null=False, default=[])
    midsupport = StringField(blank=False, null=False, default=[])
    ops = StringField(blank=False, null=False, default=[])
    prefabric_order = IntField()
    materials_needed_print = IntField()
    deleted = BooleanField(default=False)

    class Meta:
        collection = "dat_orders"
        soft_delete = {'deleted': True}
        strict = False


