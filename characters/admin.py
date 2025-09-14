from django.contrib import admin
from .models import Character, Uniform

class UniformInline(admin.TabularInline):
    model = Uniform
    extra = 1

@admin.register(Character)
class CharacterAdmin(admin.ModelAdmin):
    list_display = ('name', 'faction', 'spesies', 'instinct')
    inlines = [UniformInline]

@admin.register(Uniform)
class UniformAdmin(admin.ModelAdmin):
    list_display = ('name', 'character')
