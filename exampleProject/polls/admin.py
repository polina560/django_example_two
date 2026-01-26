from django.contrib import admin

from .models import Question, Choice

# Register your models here.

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


