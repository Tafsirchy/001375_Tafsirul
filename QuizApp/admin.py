from django.contrib import admin
from .models import QuizApp, Question, Option, Participant, QuizAppAttempt

class OptionInline(admin.TabularInline):
    model = Option
    extra = 4

class QuestionAdmin(admin.ModelAdmin):
    inlines = [OptionInline]
    list_display = ('question', 'QuizApp')
    list_filter = ('QuizApp',)
    search_fields = ('question',)

class QuestionInline(admin.TabularInline):
    model = Question
    extra = 2

class QuizAppAdmin(admin.ModelAdmin):
    inlines = [QuestionInline]
    list_display = ('title', 'description')
    search_fields = ('title',)

class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('name', 'classroom', 'age', 'gender', 'institution', 'user')
    search_fields = ('name', 'institution', 'user__username')

class QuizAppAttemptAdmin(admin.ModelAdmin):
    list_display = ('participant', 'QuizApp', 'score', 'total_questions', 'completed_at', 'position')
    list_filter = ('QuizApp', 'completed_at')
    search_fields = ('participant__name', 'QuizApp__title')

admin.site.register(QuizApp, QuizAppAdmin)
admin.site.register(Question, QuestionAdmin)
admin.site.register(Option)
admin.site.register(Participant, ParticipantAdmin)
admin.site.register(QuizAppAttempt, QuizAppAttemptAdmin)
