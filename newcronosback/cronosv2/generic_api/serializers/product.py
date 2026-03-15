from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Product, ProductCategory


class ProductGetSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Product
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductPostSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=True)
    category = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_category_id(value):
        try:
            category_id = ProductCategory.objects.get(pk=value)
        except ProductCategory.DoesNotExist:
            category_id = None

        if category_id is None:
            raise serializers.ValidationError('This product category id does not exists.')

        return value

    class Meta:
        model = Product
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Product.objects.all(),
                fields=['name', 'category_id'],
                message='The name and category_id attributes must be UNIQUE'
            )
        ]


class ProductPutSerializer(serializers.ModelSerializer):
    """
    Serializer for currency table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=False)
    category = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_category_id(value):
        try:
            category_id = ProductCategory.objects.get(pk=value)
        except ProductCategory.DoesNotExist:
            category_id = None

        if category_id is None:
            raise serializers.ValidationError('This product category id does not exists.')

        return value

    class Meta:
        model = Product
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Product.objects.all(),
                fields=['name', 'category_id'],
                message='The name and category_id attributes must be UNIQUE'
            )
        ]


class ProductGetCategoryTreeSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=False),
        required=False)
    category = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_category_id(value):
        try:
            category_id = ProductCategory.objects.get(pk=value)
        except ProductCategory.DoesNotExist:
            category_id = None

        if category_id is None:
            raise serializers.ValidationError('This product category id does not exists.')

        return value

    class Meta:
        model = Product
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductGetCategoryProductsSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=False),
        required=False)
    category = serializers.PrimaryKeyRelatedField(
        queryset=ProductCategory.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_category_id(value):
        try:
            category_id = ProductCategory.objects.get(pk=value)
        except ProductCategory.DoesNotExist:
            category_id = None

        if category_id is None:
            raise serializers.ValidationError('This product category id does not exists.')

        return value

    class Meta:
        model = Product
        exclude = ['is_removed', 'created', 'modified']
        validators = []
