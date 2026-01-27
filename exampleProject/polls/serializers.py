from rest_framework import serializers

from .models import Question, Choice, Promocode


class ChoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Choice
        fields = ['choice_text', 'votes']

class QuestionSerializer(serializers.ModelSerializer):
    # choices = serializers.StringRelatedField(
    #     many=True,
    #     read_only=True,
    #     source='choice_set'
    # )

    choices = ChoiceSerializer(
        many=True,
        read_only=True,
        source='choice_set'  # или 'choices' если есть related_name
    )
    class Meta:
        model = Question
           # fields = '__all__'
        fields = ['id', 'question_text', 'pub_date', 'choices']


class PromocodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Promocode
        fields = ['promocode']