from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator
from ..models import Line


# Crete a tuple of available options for level attribute
LEVEL_CHOICES = (
    (0, 'Brother'),
    (1, 'Child')
)


class LineGetSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """
    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LinePostSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """

    level = serializers.ChoiceField(choices=LEVEL_CHOICES, required=True)
    origin_node_name = serializers.CharField(required=True)
    name = serializers.CharField(required=True)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False, read_only=True)
    rgt = serializers.IntegerField(required=False, read_only=True)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = [
            UniqueTogetherValidator(
                queryset=Line.objects.all(),
                fields=['name'],
                message='Already exist and item with this attributes'
            )
        ]


class LinePutSerializer(serializers.ModelSerializer):
    """
    Serializer for line table (transform complex data into Python native data like JSON or XML)
    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LineGetFullTreeSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LineGetTreeLeafNodesSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LineGetTreeSinglePathSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LineGetTreeNodesDepthSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []


class LineGetSubtreeDepthSerializer(serializers.ModelSerializer):
    """

    """
    name = serializers.CharField(required=False)
    description = serializers.CharField(required=False)
    lft = serializers.IntegerField(required=False)
    rgt = serializers.IntegerField(required=False)
    parent_name = serializers.CharField(required=True)

    class Meta:
        model = Line
        exclude = ['is_removed', 'created', 'modified']
        validators = []
