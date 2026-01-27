import random

from django.shortcuts import render
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Question, Promocode
from .serializers import QuestionSerializer, PromocodeSerializer


# Create your views here.

class QuestionListCreate(generics.ListCreateAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


class QuestionDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer


class RandomPromocodeAPIView(APIView):
    """
       Получить один случайный промокод
       Только GET метод, без редактирования
       """

    def get(self, request, format=None):
        # Получаем все промокоды (или с фильтрацией)
        promocodes = Promocode.objects.all()

        if not promocodes.exists():
            return Response(
                {"detail": "No promocodes available"},
                status=status.HTTP_404_NOT_FOUND
            )

        # Выбираем случайный промокод
        random_promocode = random.choice(promocodes)
        random_promocode.count += 1
        random_promocode.save()

        # Сериализуем
        serializer = PromocodeSerializer(random_promocode)
        return Response(random_promocode.promocode)