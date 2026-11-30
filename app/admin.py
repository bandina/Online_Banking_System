from django.contrib import admin

from .models import *

# Register your models here.
admin.site.register(Account)

admin.site.register(Transcations)



# class Account_Details(admin.ModelAdmin):
#     list_display=['Acc_No','Acc_Holder_Name','Acc_Holder_Email','Acc_Holder_Mobile','Acc_Holder_Address','Acc_Holder_password','Basic_Amount','Acc_Status']

# admin.site.register(Account,Account_Details)