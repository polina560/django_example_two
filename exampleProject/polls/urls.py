from django.urls import path
from .views import QuestionListCreate, QuestionDetail

urlpatterns = [
    path('questions/', QuestionListCreate.as_view(), name='question-list'),
    path('questions/<int:pk>/', QuestionDetail.as_view(), name='question-detail'),
]