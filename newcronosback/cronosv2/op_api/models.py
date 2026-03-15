import datetime

from django_mongoengine import DynamicDocument
from mongoengine import StringField, IntField, DateTimeField, ObjectIdField, BooleanField
from mongoengine_softdelete.document import SoftDeleteNoCacheDocument


class DatOp(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of tmp_export_sae

    Args:

    Returns:

    Raises:

    Notes:
        http://docs.mongoengine.org/
    """
    _id = ObjectIdField()
    gap = StringField(default=None)
    folio = StringField(default=None)
    distributor_id = StringField(default=None)
    date_gap = DateTimeField(default=datetime.datetime.now, editable=True)
    date_production = DateTimeField(default=datetime.datetime.now, editable=True)
    date_deliver = DateTimeField(default=datetime.datetime.now, editable=True)
    date_print = DateTimeField(default=datetime.datetime.now, editable=True)
    client = StringField(default=None)
    advisor = StringField(default=None)
    type = StringField(default=None)
    color = StringField(default=None)
    status = StringField(default=None)
    op_id = IntField(default=None)
    in_use = IntField(default=None)
    finish = IntField(default=None)
    parcel = StringField(default=None)
    has_parcialities = IntField(default=None)
    printed = IntField(default=None)
    obs_to_op = StringField(default=None)
    current_op_in_gap = StringField(default=None)
    production_aproval_status = StringField(default=None)
    production_aproval_who = StringField(default=None)
    cancel_motive = StringField(default=None)
    all_ops_in_gap = StringField(default=None)
    data = StringField(default=None)
    types_inside_gap = StringField(default=None)
    rel_vano = StringField(default=None)
    rel_cassette = StringField(default=None)
    log = StringField(default=None)
    materials_needed = StringField(default=None)
    deleted = BooleanField(default=False)

    class Meta:
        collection = "dat_op"
        soft_delete = {'deleted': True}
        strict = False


