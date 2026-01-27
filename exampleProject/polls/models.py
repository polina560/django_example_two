from django.contrib.auth.models import AbstractUser, User
from django.db import models


# Create your models here.

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField("date_published")

    def __str__(self):
        return self.question_text


class Choice(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text = models.CharField(max_length=200)
    votes = models.IntegerField(default=0)

    def __str__(self):
        return self.choice_text

class CustomUser(AbstractUser):
    avatar = models.ImageField(upload_to='users/avatars/', blank=True, null=True, verbose_name='Аватар')
    date_of_birth = models.DateField(blank=True, null=True, verbose_name='Дата рождения')

    def __str__(self):
        return self.username

class Promocode(models.Model):
    title = models.CharField(max_length=200)
    promocode = models.CharField(max_length=200)
    percent = models.IntegerField(default=0)
    count = models.IntegerField(default=0)