from django.shortcuts import render,redirect

# Create your views here.

from django.contrib import auth
from django.contrib.auth.decorators import login_required

from django.views.decorators.cache import never_cache

from django.core.mail import send_mail  #1

from obs.settings import EMAIL_HOST_USER   #2


import random
from .models import *

from functools import *



def A_Login(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')
        print(username,password)
        check=auth.authenticate(username=username,password=password)
        print(check)
        if check!=None:
            auth.login(req,check)
            return redirect('Admin_Dashboard')

    return render(req,'admin/ALogin.html')


def Coustmer_Dashboard(req):
    if req.session.get('customer')!=None:
        AC_id=req.session.get('customer')
        customer_info=Account.objects.get(id=AC_id)
        if customer_info!=False:
            context={
            'customer_info':customer_info
            }
            return render(req,'coustmer/Dashboard.html',context)
        else:
            return redirect('Customer_Login')
    else:
        return redirect('Customer_Login')
@never_cache
@login_required
def logout(req):
    auth.logout(req)
    return redirect('A_Login')


@never_cache
@login_required
def Admin_Dashboard(req):
    amounts=[ x.Basic_Amount for x in Account.objects.all()]
    print(amounts)
    total_account=Account.objects.all().count()
    total_amount=reduce(lambda x,y:x+y,amounts)
    print(total_amount,total_account)
    context={
      'total_amount':total_amount,
      'total_account':total_account
    }

    return render(req,'admin/Dashboard.html',context)

@never_cache
@login_required
def Admin_Transaction(req):
    data=Transcations.objects.all()
    print(data)
    context={
        'data':data
    }
    return render(req,'admin/Transaction.html',context)

def Customer_Transaction(req):
    if req.session.get('customer')!=None:
        Ac_id=req.session.get('customer')
        customer_info=Account.objects.get(id=Ac_id)
        if customer_info!=False:
            Transaction_details=Transcations.objects.all()
            filter_Transaction_details=[]
            for x in Transaction_details:
                if str(x.From_ID)==str(customer_info.Acc_No) or str(x.To_ID)==str(customer_info.Acc_No):
                    filter_Transaction_details.append(x)
                    context={
                        'filter_Transaction_details':filter_Transaction_details,
                        'customer_info':customer_info,

                     }
                    return render(req,'coustmer/Transaction.html',context)
        else:
            return redirect('Customer_Login')

    else:
        return redirect('Customer_Login')
    #return render(req,'coustmer/Transaction.html')

@never_cache
@login_required
def New_Account(req):
    if req.method=='POST':
        first=req.POST.get('first')
        middle=req.POST.get('middle')
        last=req.POST.get('last')
        mobile=req.POST.get('mobile')
        email=req.POST.get('email')
        birthday=req.POST.get('birthday')
        password=req.POST.get('pass')
        conf=req.POST.get('conf')
        add=req.POST.get('add')
        Dep=req.POST.get('Dep')
        print(first,middle,last,mobile,email,birthday,password,conf,add,Dep)
        account_number='ACCNO'+str(mobile)[:4]+str(random.randint(00000000,99999999))
        print(account_number)
        if str(password)==str(conf):
            Account.objects.create(
                Acc_No=account_number,
                Acc_Holder_First_Name=first,
                Acc_Holder_Middle_Name=middle,
                Acc_Holder_Last_Name=last,
                Acc_Holder_DOB=birthday,
                Acc_Holder_Email=email,
                Acc_Holder_Mobile_Number=mobile,
                Acc_Holder_Address=add,
                Acc_Holder_password=password,
                Basic_Amount=Dep,  )
        else:
            return redirect('New_Account')




    
    return render(req,"admin/NewAccount.html")

@never_cache
@login_required
def ManageAccount(req):
    if req.method=='POST' and 'update' in req.POST:
        account_no=req.POST.get('account_no')
        first=req.POST.get('first')
        middle=req.POST.get('middle')
        last=req.POST.get('last')
        mobile=req.POST.get('mobile')
        add=req.POST.get('add')
        print(account_no,first,last,add,mobile,middle)
        data=Account.objects.get(Acc_No=str(account_no))
        Account.objects.filter(Acc_No=str(account_no)).update(
            Acc_Holder_First_Name=first if first!='' else data.Acc_Holder_First_Name,
            Acc_Holder_Middle_Name=middle if middle!='' else data.Acc_Holder_Middle_Name,
            Acc_Holder_Last_Name=last if last!='' else data.Acc_Holder_Last_Name,
            Acc_Holder_Mobile_Number=mobile if mobile!='' else data.Acc_Holder_Mobile_Number,
            Acc_Holder_Address=add  if add!='' else data.Acc_Holder_Address,



        )
    if req.method=='POST' and 'delete' in req.POST:
        account_no=req.POST.get('account_no')
        Account.objects.filter(Acc_No=str(account_no)).update(
           Acc_Status=False 
        )

    if req.method=='POST' and 'activate' in req.POST:
        account_no=req.POST.get('account_no')
        Account.objects.filter(Acc_No=str(account_no)).update(
           Acc_Status=True 
        )


    return render(req,'admin/ManageAccount.html')

@never_cache
@login_required
def Deposit(req):
    if req.method=='POST':
        account_no=req.POST.get('account_no')
        Dep=req.POST.get('Dep')
        credit_amount=Account.objects.get(Acc_No=account_no)
        Account.objects.filter(Acc_No=account_no).update(
            Basic_Amount=credit_amount.Basic_Amount+eval(Dep)
        )
    return render(req,'admin/Deposit.html')

def Amount_Transfer(req):
    if req.session.get('customer')!=None:
        Ac_id=req.session.get('customer')
        customer_info=Account.objects.get(id=Ac_id)
        if customer_info!=False:
            if req.method=='POST':
                Transfer_ACC_Id=req.POST.get('TransferAccount_Number')
                holder_name=req.POST.get('holder_name')
                amount=req.POST.get('amount')
            #Transcations
                check=Account.objects.filter(Acc_No=Transfer_ACC_Id).exists()
                if check:
                    credit_amount=Account.objects.get(Acc_No=Transfer_ACC_Id)
                    Account.objects.filter(Acc_No=Transfer_ACC_Id).update(
                        Basic_Amount=credit_amount.Basic_Amount+eval(amount)
                    )
                    debit_amount=Account.objects.get(Acc_No=customer_info.Acc_No)
                    Account.objects.filter(Acc_No=customer_info.Acc_No).update(
                        Basic_Amount=debit_amount.Basic_Amount-eval(amount)
                    )
                    Transcations.objects.create(
                        TID='TID'+str(Ac_id)[-4:]+str(Transfer_ACC_Id)[-4:]+str(random.randint(0000,9999)),
                        From_ID=customer_info.Acc_No,
                        To_ID=Transfer_ACC_Id,
                        T_status=False,
                        T_Amount=amount
                     )
                else:
                    return redirect('Amount_Transfer')
        else:
            return redirect('Customer_Login')




        AC_id=req.session.get('customer')
        customer_info=Account.objects.get(id=AC_id)
        context={
            'customer_info':customer_info
        }
        
    

        return render(req,'coustmer/Amount_Transfer.html',context)
    else:
        return redirect('Customer_Login')
    
    #return render(req,'coustmer/Amount_Transfer.html')

def settings(req):
    if req.session.get('customer')!=None:
        AC_id=req.session.get('customer')
        customer_info=Account.objects.get(id=AC_id)

        if req.method=="POST":
            account_no=req.POST.get('account_no')
            email=req.POST.get('email')
            pass1=req.POST.get('pass')
            profile=req.FILES.get('profile')
            data=Account.objects.get(Acc_No=customer_info.Acc_No)
            data.Acc_Holder_Email=email if email!='' else  customer_info.Acc_Holder_Email
            data.Acc_Holder_password=pass1 if pass1!='' else customer_info.Acc_Holder_password
            print(profile,email,account_no, pass1)
            if profile!='':
                # data=Account.objects.get(Acc_No=customer_info)
                data.profile=profile
            data.save()
            
        return render(req,'coustmer/settings.html')
    else:
        return redirect('Customer_Login')
    #return render(req,'coustmer/settings.html')

def Customer_Login(req):
    if req.method=='POST':
        username=req.POST.get('username')
        password=req.POST.get('password')
        print(username,password)
        check=Account.objects.filter(Acc_Holder_Mobile_Number=username,Acc_Holder_password=eval(password),Acc_Status=True).exists()
        print(check)
        if check:
            data=Account.objects.get(Acc_Holder_Mobile_Number=username,Acc_Holder_password=eval(password))
            subject='Customer Login Status'
            message='Your Login is Successfully Done!'
            To_email=[data.Acc_Holder_Email]
            from_email=EMAIL_HOST_USER
            print(from_email,To_email)
            send_mail(
                subject,
                message,
                from_email,
                To_email

            )


            req.session['customer']=data.id
            return redirect('Coustmer_Dashboard')
        else:
            return redirect('Customer_Login')
    return render(req,'coustmer/Customer_login.html')

def sessionlogout(req):
    if req.session.get('customer')!=None:
        del req.session['customer']
        return redirect('Customer_Login')
