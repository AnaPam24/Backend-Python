from django.db import models
from django.contrib.auth.models import User
from model_utils.models import TimeStampedModel, SoftDeletableModel
from generic_api.models import Currency, Unit, Language, Country, State, RoadType, City
# Mongo models
from django_mongoengine import DynamicDocument
from mongoengine_softdelete.document import SoftDeleteNoCacheDocument
from mongoengine import StringField, IntField, ListField, ObjectIdField, BooleanField, DictField


class UserType(TimeStampedModel, SoftDeletableModel):
    """
    Available user types [distributor, departmental, personal...]
    """
    name = models.CharField(max_length=50)
    description = models.TextField(blank=True)
    mongo_collection_name = models.CharField(max_length=200, blank=True)

    class Meta:
        db_table = "user_type"


class UserProfile(TimeStampedModel, SoftDeletableModel):
    """
    Extra attributes for users
    """
    type = models.ForeignKey(UserType, on_delete=models.DO_NOTHING)
    # user = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    user = models.ForeignKey(User, related_name='profiles', on_delete=models.CASCADE)

    price_lists = models.ManyToManyField(
        'erp_api.PriceList',
        through='erp_api.PriceListUserProfiles',
        related_name='user_profiles')

    lines = models.ManyToManyField(
        'generic_api.Line',
        through='generic_api.LineUserProfiles',
        related_name='user_profiles')

    mongo_id = models.CharField(max_length=100, null=True, blank=True, default=None)
    user_id = models.BigAutoField
    sae_client = models.BigIntegerField(
        help_text='Equivalent to sae_id in original mongodb "cat_client"',
        blank=True,
        default=None,
        null=True
    )
    type_id = models.BigAutoField
    alias = models.CharField(max_length=255, blank=True, default=None, null=True)
    is_active = models.BooleanField(default=True, blank=True, null=True)

    class Meta:
        db_table = "user_profile"


class Address(TimeStampedModel, SoftDeletableModel):
    """

    """
    profile = models.ForeignKey(UserProfile, on_delete=models.DO_NOTHING)
    type = models.ForeignKey(RoadType, on_delete=models.DO_NOTHING)
    city = models.ForeignKey(City, on_delete=models.DO_NOTHING)
    state = models.ForeignKey(State, on_delete=models.DO_NOTHING)
    country = models.ForeignKey(Country, on_delete=models.DO_NOTHING)

    profile_id = models.BigAutoField
    type_id = models.BigAutoField
    street = models.CharField(max_length=250, blank=False)
    num_ext = models.CharField(blank=False, max_length=10)
    num_int = models.CharField(blank=True, default=None, max_length=10)
    extra = models.CharField(max_length=250, blank=True, default=None, help_text='Fraccionamiento, for example...')
    neighborhood = models.CharField(max_length=250, blank=True, default=None, help_text='Colonia')
    zipcode = models.CharField(max_length=6, blank=False)
    city_id = models.BigAutoField
    state_id = models.BigAutoField
    country_id = models.BigAutoField

    class Meta:
        db_table = "address"


class UserConfiguration(TimeStampedModel, SoftDeletableModel):
    """
    User preferences
    """
    currency = models.ForeignKey(Currency, on_delete=models.DO_NOTHING)
    unit = models.ForeignKey(Unit, on_delete=models.DO_NOTHING)
    language = models.ForeignKey(Language, on_delete=models.DO_NOTHING)
    user = models.ForeignKey(User, on_delete=models.DO_NOTHING, default=1)

    user_id = models.BigAutoField
    currency_id = models.BigAutoField
    unit_id = models.BigAutoField
    language_id = models.BigAutoField

    class Meta:
        db_table = "user_configuration"


class CatClients(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of CatClients mongo model

    Args:

    Returns:

    Raises:

    Notes:
        http://docs.mongoengine.org/
    """
    _id = ObjectIdField()
    name = StringField(default=None)
    alias = StringField(default=None)
    email = StringField(default=None)
    usr = StringField(default=None)
    type = StringField(default=None)
    descount = IntField(default=None)
    id_sae = StringField(default=None)
    just_query = IntField(default=None)
    its_wolken = IntField(default=None)
    its_departamental = IntField(default=None)
    its_seller_account = IntField(default=None)
    active = BooleanField(default=True)
    pwd = StringField(default=None)
    pl = StringField(default=None)
    sys_menu = DictField(default=None)
    id_autoincrement = IntField(default=None)
    calc_iva_dist = IntField(default=0)
    calc_iva_gabin = IntField(default=0)
    cta_master = IntField(default=0)

    class Meta:
        collection = "cat_clients"
        soft_delete = {'deleted': True}
        strict = False


