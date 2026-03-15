from django.db import models
from model_utils.models import TimeStampedModel, SoftDeletableModel


class Currency(TimeStampedModel, SoftDeletableModel):
    """
    Available currencies
    """
    name = models.CharField(max_length=40)
    code = models.CharField(max_length=4)
    symbol = models.CharField(max_length=3)
    description = models.CharField(max_length=150, blank=True)

    class Meta:
        db_table = "currency"


class Unit(TimeStampedModel, SoftDeletableModel):
    """
    Available units
    """
    name = models.CharField(max_length=40)
    symbol = models.CharField(max_length=3)
    description = models.CharField(max_length=150, blank=True)

    class Meta:
        db_table = "unit"


class Language(TimeStampedModel, SoftDeletableModel):
    """
    Available languages
    """
    name = models.CharField(max_length=40)
    code = models.CharField(max_length=4, blank=True)

    class Meta:
        db_table = "language"


class Line(TimeStampedModel, SoftDeletableModel):
    """
    Available line categories
    """
    name = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    lft = models.BigIntegerField(default=1)
    rgt = models.BigIntegerField(default=1)

    class Meta:
        db_table = "line"


class ProductCategory(TimeStampedModel, SoftDeletableModel):
    """
    Available product categories
    """
    line = models.ForeignKey(Line, on_delete=models.DO_NOTHING)

    line_id = models.BigAutoField
    name = models.CharField(max_length=250)
    description = models.TextField(blank=True)
    lft = models.BigIntegerField(default=1)
    rgt = models.BigIntegerField(default=1)

    class Meta:
        db_table = "product_category"


class Product(TimeStampedModel, SoftDeletableModel):
    """
    Available products line
    """
    category = models.ForeignKey(ProductCategory, on_delete=models.DO_NOTHING)

    category_id = models.BigAutoField
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "product"


class RoadType(TimeStampedModel, SoftDeletableModel):
    """

    """
    name = models.CharField(max_length=150, blank=False)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "road_type"


class Country(TimeStampedModel, SoftDeletableModel):
    """

    """
    name = models.CharField(max_length=150, blank=False)
    description = models.TextField(blank=True)
    # Country codes: https://www.iban.com/country-codes
    alpha2_code = models.CharField(max_length=2, blank=False)
    alpha3_code = models.CharField(max_length=3, blank=False)
    numeric_code = models.CharField(max_length=3, blank=False)

    class Meta:
        db_table = "country"


class State(TimeStampedModel, SoftDeletableModel):
    """

    """
    country = models.ForeignKey(Country, on_delete=models.DO_NOTHING)

    country_id = models.BigAutoField
    name = models.CharField(max_length=150, blank=False)
    description = models.TextField(blank=True)
    code = models.CharField(max_length=5, blank=True)

    class Meta:
        db_table = "state"


class City(TimeStampedModel, SoftDeletableModel):
    """

    """
    state = models.ForeignKey(State, on_delete=models.DO_NOTHING)

    state_id = models.BigAutoField
    name = models.CharField(max_length=150, blank=False)
    description = models.TextField(blank=True, default=None)
    lat = models.CharField(blank=True, max_length=100)
    lng = models.CharField(blank=True, max_length=100)

    class Meta:
        db_table = "city"


class LineUserProfiles(models.Model):
    """

    """
    line = models.ForeignKey(Line, related_name='line_user_profiles', on_delete=models.DO_NOTHING)
    user_profile = models.ForeignKey(
        'user_api.UserProfile',
        related_name='line_user_profiles',
        on_delete=models.DO_NOTHING)

    class Meta:
        db_table = "line_user_profiles"
