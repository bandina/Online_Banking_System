from django.db import models
from datetime import *
# Create your models here.

class Account(models.Model):
    Acc_No=models.CharField(max_length=150,null=False,blank=False)
    Acc_Holder_First_Name=models.CharField(max_length=150,null=True,blank=False)
    Acc_Holder_Middle_Name=models.CharField(max_length=150,null=True,blank=True)
    Acc_Holder_Last_Name=models.CharField(max_length=15,null=True,blank=True)
    Acc_Holder_DOB=models.DateField(default=date.today(),null=True,blank=False)
    Acc_Holder_Email=models.EmailField(max_length=200,null=True,blank=False)
    Acc_Holder_Mobile_Number=models.CharField(max_length=150,null=True,blank=False)
    Acc_Holder_Address=models.TextField(max_length=150,null=True,blank=False)
    Acc_Holder_password=models.CharField(max_length=200,null=True,blank=False)
    profile=models.ImageField(upload_to='Customer_Profile',null=True,blank=False)
    Basic_Amount=models.IntegerField()
    Acc_Status=models.BooleanField(default=True)

    def __str__(self):
        return str(self.Acc_Holder_First_Name)




class Transcations(models.Model):
    TID=models.CharField(max_length=150,null=False,blank=False)
    From_ID=models.CharField(max_length=150,null=False,blank=False)
    To_ID=models.CharField(max_length=150,null=False,blank=False)
    T_status=models.BooleanField(default=False,null=False,blank=False)
    T_Date_Time=models.DateTimeField(default=datetime.now(),null=True,blank=False)
    T_Amount=models.CharField(max_length=150,null=False,blank=False)



