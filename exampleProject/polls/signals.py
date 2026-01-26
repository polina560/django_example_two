from django.db.models.signals import pre_save, post_save
from django.dispatch import receiver

from polls.models import Question, Choice


@receiver(pre_save, sender=Question)
def add_choice(sender, **kwargs):
    print("Request finished!")


# @receiver(post_save, sender=Question)
# def create_default_choices(sender, instance, created, **kwargs):
#     """
#     Автоматически создает 4 стандартных ответа при создании вопроса
#     """
#     if created and instance.choices_text:
#         Choice.objects.create(
#             question=instance,
#             choice_text=instance.choice_text,
#             votes=0
#         )