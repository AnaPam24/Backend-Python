from django_mongoengine import DynamicDocument, EmbeddedDocument
from mongoengine import (StringField, IntField, ListField, EmbeddedDocumentListField,
                         DecimalField, ObjectIdField, BooleanField, DictField, EmbeddedDocumentField)
from mongoengine_softdelete.document import SoftDeleteNoCacheDocument
from django.db import models
from bson.objectid import ObjectId


class NestedDocProperties(EmbeddedDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    catego_inv = StringField(max_length=255, unique=False, default=None)


class NestedDocWareHouse(EmbeddedDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    MP = IntField(default=0)
    PT = IntField(default=0)
    P = IntField(default=0)
    DESC = IntField(default=0)
    DEV = IntField(default=0)
    TRANS0 = IntField(default=0)
    AP = IntField(default=0)


class CatComponents(DynamicDocument, SoftDeleteNoCacheDocument):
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
    component_code = StringField(blank=False, null=False)
    component_name = StringField(blank=False, null=False)
    avg_unit = StringField(blank=False, null=False)
    properties_inv = NestedDocProperties
    warehouse = NestedDocWareHouse
    min_stock = DecimalField(blank=False, default=0, decimal_places=2, max_digits=10)
    max_stock = DecimalField(blank=False, default=0, decimal_places=2, max_digits=10)
    properties = DictField(blank=True, default={})
    properties_sales = DictField(blank=True, default={})
    lines_data = DictField(blank=True, default={})
    providers = ListField(blank=True, default=[])
    type = IntField(blank=False, default=0)
    base_price = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    tariff_fraction = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    purchase_min_qty = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    img = StringField(blank=True, default=None)
    warehouse_init = StringField(blank=True, default=None)
    passByDailyInv = BooleanField(blank=False, default=False)
    pl = DictField(blank=True, default={})

    class Meta:
        collection = "cat_components"
        soft_delete = {'deleted': True}
        strict = False


class CatSupply(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of dat_order

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """

    class CatSupplyAvg(models.TextChoices):
        """

        """
        TABLE = ("TBL", "Table")
        METER = ("M", "Meter")
        SQUARE_METER = ("M2", "Square meter")
        LINEAL_METER = ("ML", "Lineal meter")
        PART = ("PZ", "Part")
        KILOGRAM = ('KG', 'Kilogram')
        RL = ('RL', 'Rl')
        JG = ('JG', 'Jg')
        CJ = ('CJ', 'Cj')
        KT = ('KT', 'Kt')

    class CatSupplyWarehouse(models.TextChoices):
        """

        """
        RAW_MATERIAL = ("MP", "Raw material")
        FINISHED_PRODUCT = ("PT", "Finished product")
        PRODUCTION = ("P", "Production")
        DISCONTINUED = ("DESC", "Discontinued")
        RETURN = ("DEV", "Return")
        TRANSFER = ("TRANS", "Transfer")
        PULLED_APART = ("AP", "Pulled apart")

    class NestedDocSupplyByTable(EmbeddedDocument):
        """
        Description of nested "a"

        Args:

        Returns:

        Raises:

        Notes:
            Main documentation: http://docs.mongoengine.org/
            Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

        """
        _id = ObjectIdField(required=True, default=ObjectId, unique=True, primary_key=True, auto_created=False)
        reference_to = StringField(required=True, blank=False)
        models = ListField(blank=True, default=[])
        product_types = ListField(blank=True, default=[])
        prices = DictField(blank=True, default={})

    _id = ObjectIdField()
    avg_unit = models.TextField(choices=CatSupplyAvg.choices, default=CatSupplyAvg.SQUARE_METER)
    component_code = StringField(blank=True, null=True, default=None)
    component_name = StringField(blank=True, null=True, default=None)
    warehouse_init = models.TextField(choices=CatSupplyWarehouse.choices, default=CatSupplyWarehouse.RAW_MATERIAL)
    properties_inv = NestedDocProperties
    warehouse = NestedDocWareHouse
    min_stock = DecimalField(blank=False, default=0, decimal_places=2, max_digits=10)
    max_stock = DecimalField(blank=False, default=0, decimal_places=2, max_digits=10)
    properties = DictField(blank=True, default={})
    properties_sales = DictField(blank=True, default={})
    lines_data = DictField(blank=True, default={})
    providers = ListField(blank=True, default=[])
    type = IntField(blank=False, default=0)
    base_price = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    tariff_fraction = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    purchase_min_qty = DecimalField(blank=True, default=0, decimal_places=2, max_digits=10)
    img = StringField(blank=True, default=None)
    table_prices = NestedDocSupplyByTable

    class Meta:
        collection = "cat_supplies"
        soft_delete = {'deleted': True}
        strict = False


class CatProductHomedepotCurtainHeadbands(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_homedepot_curtain_headbands"
        soft_delete = {'deleted': True}
        strict = False


class CatProductHomedepotCurtainrods(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    type = ListField(blank=True, default=[])

    class Meta:
        collection = "cat_product_homedepot_curtainrods"
        soft_delete = {'deleted': True}
        strict = False


class CatProductHomedepotFabricsByTable(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_homedepot_fabrics_by_table"
        soft_delete = {'deleted': True}
        strict = False


class CatProductPaldiFrabicsByTable(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_paldi_fabrics_by_table"
        soft_delete = {'deleted': True}
        strict = False


class CatProductWolkenCovers(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    type = ListField(blank=True, default=[])

    class Meta:
        collection = "cat_product_wolken_covers"
        soft_delete = {'deleted': True}
        strict = False


class CatProductWolkenCurtainHeadbands(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_wolken_curtain_headbands"
        soft_delete = {'deleted': True}
        strict = False


class CatProductWolkenCurtainrods(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    type = ListField(blank=True, default=[])

    class Meta:
        collection = "cat_product_wolken_curtainrods"
        soft_delete = {'deleted': True}
        strict = False


class CatProductWolkenCurtains(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    type = ListField(blank=True, default=[])

    class Meta:
        collection = "cat_product_wolken_curtains"
        soft_delete = {'deleted': True}
        strict = False


class CatProductWolkenFabricsByTable(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_wolken_fabrics_by_table"
        soft_delete = {'deleted': True}
        strict = False


class CatProductGabinAwnings(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    name = StringField(blank=False)
    model = StringField(blank=False)
    features = DictField(blank=True, default={})
    base_prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_gabin_awnings"
        soft_delete = {'deleted': True}
        strict = False


class CatProductGabinFabricsByTable(DynamicDocument, SoftDeleteNoCacheDocument):
    """
    Description of nested "a"

    Args:

    Returns:

    Raises:

    Notes:
        Main documentation: http://docs.mongoengine.org/
        Nested documents: https://www.programcreek.com/python/example/54546/mongoengine.EmbeddedDocument

    """
    _id = ObjectIdField()
    models = ListField(blank=True, default=[])
    product_types = ListField(blank=True, default=[])
    prices = DictField(blank=True, default={})

    class Meta:
        collection = "cat_product_gabin_fabrics_by_table"
        soft_delete = {'deleted': True}
        strict = False
