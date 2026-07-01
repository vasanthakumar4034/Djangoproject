from django.contrib import admin

# Register your models here.
from vasanth.models import student

admin.site.register(student)  

class studentAdmin(admin.ModelAdmin):
    list_display=['id','name','fathername','contact','location']

# Register your models here.
