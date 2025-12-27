from django.contrib import admin
from .models import Talaba, Muallif, Kitob, Admin, Record


if admin.site.is_registered(Admin):
    admin.site.unregister(Admin)

@admin.register(Admin)
class KutubxonachiAdmin(admin.ModelAdmin):
    list_display = ('name', 'work_time')
    list_filter = ('work_time',)
    search_fields = ('name',)

if admin.site.is_registered(Muallif):
    admin.site.unregister(Muallif)

@admin.register(Muallif)
class MuallifAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'books_quantity', 'alive', 'birthdate')
    list_display_links = ('id', 'name')
    list_filter = ('alive',)
    search_fields = ('name',)
    list_editable = ('books_quantity', 'alive')

if not admin.site.is_registered(Talaba):
    admin.site.register(Talaba)

if not admin.site.is_registered(Kitob):
    admin.site.register(Kitob)

if not admin.site.is_registered(Record):
    admin.site.register(Record)