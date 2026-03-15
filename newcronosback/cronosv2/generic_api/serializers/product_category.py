from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import ProductCategory, Line


# Crete a tuple of available options for level attribute
LEVEL_CHOICES = (
    (0, 'Brother'),
    (1, 'Child')
)


class ProductCategoryGetSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryPostSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """

    level = serializers.ChoiceField(choices=LEVEL_CHOICES, required=True)
    origin_node_name = serializers.CharField(required=True)
    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False, read_only=True)
    rgt = serializers.IntegerField(required=False, read_only=True)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=ProductCategory.objects.all(),
                fields=['name', 'line_id'],
                message='Already exist and item with this attributes'
            )
        ]


class ProductCategoryPutSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryGetFullTreeSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryGetTreeLeafNodesSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryGetTreeSinglePathSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryGetTreeNodesDepthSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class ProductCategoryGetSubtreeDepthSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)
    line_id = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=True)
    line = serializers.PrimaryKeyRelatedField(
        queryset=Line.objects.all().values_list('id', flat=True),
        required=False)

    @staticmethod
    def validate_line_id(value):
        try:
            line_id = Line.objects.get(pk=value)
        except Line.DoesNotExist:
            line_id = None

        if line_id is None:
            raise serializers.ValidationError('This line id not exists.')

        return value

    class Meta:
        model = ProductCategory
        exclude = ['is_removed', 'created', 'modified']
        validators = []
