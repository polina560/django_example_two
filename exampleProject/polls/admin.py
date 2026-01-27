from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Question, Choice, CustomUser


# @admin.register(Choice)
# class ChoiceAdmin(admin.ModelAdmin):
#     list_display = ('choice_text', 'votes')

class ChoiceInline(admin.StackedInline): # Можно исепользовать admin.TabularInline
    model = Choice

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]

# admin.site.register(Choice)
# admin.site.register(Question, QuestionAdmin)

# Определяем новый класс настроек для модели User
class CustomUserAdmin(UserAdmin):
    # Добавляем новые поля в формы создания/редактирования в админке
    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительная информация', {'fields': ('avatar', 'date_of_birth')}),
    )
    # Добавляем новые поля в форму добавления пользователя
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Дополнительная информация', {'fields': ('avatar', 'date_of_birth')}),
    )

admin.site.register(CustomUser, CustomUserAdmin)


