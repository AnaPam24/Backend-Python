from django.db import models
from user_api.models import UserProfile
from model_utils.models import TimeStampedModel, SoftDeletableModel


class PriceList(TimeStampedModel, SoftDeletableModel):
    """

    """
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    class Meta:
        db_table = "price_list"


class PriceListUserProfiles(models.Model):
    """

    """
    price_list = models.ForeignKey(PriceList, related_name='price_list_user_profiles', on_delete=models.DO_NOTHING)
    user_profile = models.ForeignKey(UserProfile, related_name='price_list_user_profiles', on_delete=models.DO_NOTHING)
    is_active = models.BooleanField(blank=False, null=False, default=True)

    class Meta:
        db_table = "price_list_user_profiles"
        constraints = [
            models.UniqueConstraint(
                fields=['price_list_id', 'user_profile_id', 'is_active'], name='unique_migration_price_list_combination'
            )
        ]


class PriceListSupplies(models.Model):
    """

    """
    price_list = models.ForeignKey(PriceList, related_name='PriceListComponents', on_delete=models.DO_NOTHING)
    product_id = models.TextField(blank=True)
    is_public_price = models.BooleanField(blank=False, null=False, default=True)

    class Meta:
        db_table = "price_list_supplies"

