from django.contrib import admin

# Register your models here.


from .models import Questions ,UserData, Result


admin.site.register(Questions)
admin.site.register(UserData)
admin.site.register(Result)