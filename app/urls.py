
from django.urls import path

from .views import *

urlpatterns = [

    path('Admin_Dashboard',Admin_Dashboard,name="Admin_Dashboard"),
    path('Coustmer_Dashboard',Coustmer_Dashboard,name="Coustmer_Dashboard"),
    path('Admin_Transaction',Admin_Transaction,name="Admin_Transaction"),
    path('Customer_Transaction',Customer_Transaction,name="Customer_Transaction"),
    path('New_Account',New_Account,name="New_Account"),
    path('ManageAccount',ManageAccount,name="ManageAccount"),
    path('Deposit',Deposit,name="Deposit"),
    path('Amount_Transfer',Amount_Transfer,name="Amount_Transfer"),
    path('settings',settings,name="settings"),
    path('',A_Login,name="A_Login"),
    path('adminlogout',logout,name="logout"),
    path('Customer_Login',Customer_Login,name="Customer_Login"),
    path('sessionlogout',sessionlogout,name="sessionlogout"),
  

]
