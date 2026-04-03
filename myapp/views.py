from django.http import HttpResponse
from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import * 
from .form import *
from django.contrib.auth import logout
from django.conf import settings
from .DB import DbConnection
import json
from datetime import date
from django.core.mail import send_mail
dbobj=DbConnection()
def signup(request):
    return render(request,'signup.html')

def signupaction(request):
    username=request.POST['txtusername']
    password=request.POST['txtpassword']
    role=request.POST['txtrole']
    firstname=request.POST['txtfirstname']
    lastname=request.POST['txtlastname']
    mobile=request.POST['txtmobile']
    email=request.POST['txtemail']
    status=0
    useraccount=UserAccount.objects.create(username=username,password=password,role=role,firstname=firstname,lastname=lastname,mobile=mobile,email=email,status=status)
    try:
        useraccount.save()
        return redirect(login)
    except:
        errmsg='User Registration Failed'
        return render(request,'signup.html',{'errmsg':errmsg})
    

    
def home(request):
    role=request.session['role']
    if role=='admin':
        return render(request,'adminhome.html')
    elif role=='labadmin':
        username1=request.session["username"]
        lab=Lab.objects.get(username=username1)
        labname=lab.labname
        username=lab.username
        address=lab.address
        request.session['labname'] = labname
            
            # Store the booking details in a session variable
        booking_details = []
        bookings = Book.objects.filter(tname__in=Addtest.objects.filter(labname=labname).values('tname'))
        for booking in bookings:
            booking_details.append({
                    'username': booking.username,
                    'tname': booking.tname,
                    'date': str(booking.bdate),
                    'time': booking.btime,
                    'status': booking.status,
                })
            request.session['booking_details'] = booking_details
        return render(request,'labhome.html',{'labname':labname,'username':username,'address':address,'bookings': booking_details} ) 
    
    elif role=='patient':
        login = Addtest.objects.all()       
        return render(request,'patienthome.html', {'logins':login})
    else:
        return render(request,'motherhome.html')
    
def login(request):
    form=UserAccountForm()
    return render(request,'login.html',{'form':form})
def viewpatient(request):
    login = Addtest.objects.all()       
    return render(request,'patienthome.html', {'logins':login})


def loginaction(request):
    username=request.POST["username"]
    password=request.POST["password"]
    record=UserAccount.objects.filter(username=username,password=password,status=1)
    if record.count()>0:
        record=UserAccount.objects.get(username=username,password=password)
        request.session['username'] = record.username
        request.session['role']=record.role
        if record.role=='admin':
            
            return render(request,'adminhome.html')
        elif record.role == 'labadmin':
            lab = Lab.objects.get(username=username)
            labname = lab.labname
            username = lab.username
            address = lab.address
            request.session['labname'] = labname
            
            # Store the booking details in a session variable
            booking_details = []
            bookings = Book.objects.filter(tname__in=Addtest.objects.filter(labname=labname).values('tname'))
            for booking in bookings:
                booking_details.append({
                    'username': booking.username,
                    'tname': booking.tname,
                    'date': str(booking.bdate),
                    'time': booking.btime,
                    'status': booking.status,
                })
            request.session['booking_details'] = booking_details
    
            return render(request, 'labhome.html', {'labname': labname, 'username': username, 'address': address, 'bookings': booking_details})

        elif record.role=='patient':
            return redirect(viewpatient)
        
        
    else:
        # form=UserAccountForm(initial={'role': 'user'})
        form=UserAccountForm()
        return render(request,'login.html',{'errmsg':'Invlid username or password, or your account is not activated','form':form})

def editlogin(request,username):
    login = UserAccount.objects.get(username=username)
    return render(request,'editlogin.html', {'login':login})

def updatelogin(request, username):
    login = UserAccount.objects.get(username=username)
    form = UserAccountForm(request.POST, instance = login)
    if form.is_valid():
        form.save()
        return render(request,'editusers.html')
    else:
        login = UserAccount.objects.get(username=username)
        return render(request,'editlogin.html', {'login':login})

def deletelogin(request, username):
    login = UserAccount.objects.get(username=username)
    login.delete()
    logins=UserAccount.objects.all()
    return render(request,'adminhome.html',{'logins':logins})

def editprofile(request):
    username=request.session['username']
    login = UserAccount.objects.get(username=username)
    return render(request,'editprofile.html', {'login':login})

def updateprofile(request):
    username=request.session['username']
    firstname=request.POST['txtfirstname']
    lastname=request.POST['txtlastname']
    mobile=request.POST['txtmobile']
    email=request.POST['txtemail']

    sql="update useraccount set firstname=%s, lastname=%s, mobile=%s ,email=%s where username=%s"
    val=(firstname,lastname,mobile,username,email)
    try:
        dbobj.executenonquery(sql,val)
        return redirect(request,'editprofile.html')
    except:
        errmsg='Update Failed'
        username=request.session['username']
        login = UserAccount.objects.get(username=username)
        # return render(request,'editprofile.html', {'login':login,'errmsg':errmsg})
        
def custom_logout(request):
    logout(request)
    return redirect('login')

def changepassword(request):
    return render(request,'changepassword.html')

def updatepassword(request):
    password=request.POST['password']
    newpassword=request.POST['newpassword']
    confirmpassword=request.POST['confirmpassword']
    username=request.session['username']
    sql="select password from useraccount where username=%s"
    val=(username,)
    p=getstring(sql,val)
    if p==password:
        if newpassword==confirmpassword:
            sql="update useraccount set password=%s where username=%s"
            val=(newpassword,username)
            if dbobj.executenonquery(sql,val):
                errmsg='Password changed successfully'
                return render(request,'changepassword.html',{'errmsg':errmsg})
            else:
                errmsg='Unable to change password at this time'
                return render(request,'changepassword.html',{'errmsg':errmsg})
        else:
            errmsg='New Password and Confirm Password must be the same'
            return render(request,'changepassword.html',{'errmsg':errmsg})
    else:
        errmsg='Invalid Current Password'
        return render(request,'changepassword.html',{'errmsg':errmsg})
    


    

def getstring(sql,val):
    d=dbobj.selectrecords(sql,val)
    print(sql)
    s=""
    for row in d:
        s=row[0]
    print("password:"+str(s))
    return s

def validateuser(request):
    logins=UserAccount.objects.filter(status=0)
    return render(request,'validateuser.html',{'logins':logins})

def approveuser(request,username):
    sql="update useraccount set status=1 where username=%s"
    print(sql)
    val=(username,)
    if dbobj.executenonquery(sql,val):
        logins=UserAccount.objects.filter(status=0)
        return render(request,'validateuser.html',{'logins':logins})
    else:
        logins=UserAccount.objects.filter(status=0)
        return render(request,'validateuser.html',{'logins':logins})

def rejectuser(request,username):
    sql="delete from useraccount where username=%s"
    val=(username,)
    if dbobj.executenonquery(sql,val):
        logins=UserAccount.objects.filter(status=0)
        return render(request,'validateuser.html',{'logins':logins})
    else:
        logins=UserAccount.objects.filter(status=0)
        return render(request,'validateuser.html',{'logins':logins})

def editusers(request):
    logins=UserAccount.objects.all()
    return render(request,'editusers.html',{'logins':logins})
#######################################################################################################################
#test#

def addtest(request):
    labname=request.session['labname'] 
    view=Addtest.objects.all()
    return render(request,'addtest.html',{'logins':view,'labname':labname})
def addtest2(request):
   
    view=Addtest.objects.all()
    return render(request,'addtest2.html',{'logins':view})

def addtestaction2(request):
     
    tname=request.POST['tname']
    tdes=request.POST['tdes']
    labname=request.POST['labname']
    rate=request.POST['rate']
    status=0
    test=Addtest.objects.create(tname=tname,tdes=tdes,labname=labname,rate=rate,status=status)
    try:
        test.save()
        return redirect(viewtest)
    except:
        errmsg='cannot add test'
        return render(request,'/',{'errmsg':errmsg})

def addtestaction(request):
     
    tname=request.POST['tname']
    tdes=request.POST['tdes']
    labname=request.POST['labname']
    rate=request.POST['rate']
    status=0
    test=Addtest.objects.create(tname=tname,tdes=tdes,labname=labname,rate=rate,status=status)
    try:
        test.save()
        return redirect(viewtest2)
    except:
        errmsg='cannot add test'
        return render(request,'/',{'errmsg':errmsg})
    


    
def viewtest(request):
    view=Addtest.objects.all()
    return render(request,'viewtest.html',{'logins':view})

def viewtest2(request):
    labname=request.session['labname'] 
    view=Addtest.objects.filter(labname=labname)
    return render(request,'viewtest2.html',{'logins':view})

def edittest(request,tid):
    edit=Addtest.objects.get(tid=tid)
    return render(request,'edittest.html',{'logins':edit})

def deltest(request, tid):
  delete = Addtest.objects.get(tid=tid)
  delete.delete()
  logins=Addtest.objects.all()
  return render(request,'viewtest2.html',{'logins':logins})

def updatetest(request, tid):
    uptest = Addtest.objects.get(tid=tid)
    form = AddtestForm(request.POST, instance = uptest)
    if form.is_valid():
        form.save()
        view=Addtest.objects.all()
        return render(request,'viewtest2.html',{'logins':view})
    else:
        uptest = Addtest.objects.get(tid=tid)
        return render(request,'edittest.html', {'logins':uptest})
    #########################################################################################################################################################################################33
    #lab#

def addlab(request):
    return render(request,'addlab.html')

def addlabaction(request):
    labname=request.POST['txtlabname']
    location=request.POST['txtlocation']
    address=request.POST['txtaddress']
    mobile=request.POST['txtmobile']
    email=request.POST['txtemail']
    username=request.POST['txtusername']
    password=request.POST['txtpassword']
    lab1=Lab.objects.create(username=username,labname=labname,location=location,address=address,mobile=mobile,email=email)
    role="labadmin"
    status=1
    us=UserAccount.objects.create(username=username,password=password,role=role,status=status)
    try:
        lab1.save()
        us.save()
        return redirect(viewlab)
    except:
        errmsg='cannot add lab1'
        return render(request,'/',{'errmsg':errmsg})
    
    
    
def viewlab(request):
    labs=Lab.objects.all()
    return render(request,'viewlab.html',{'labs':labs})


def editlab(request,labname):
    edit=Lab.objects.get(labname=labname)
    return render(request,'editlab.html',{'logins':edit})

def dellab(request,labname):
  
  delete=Lab.objects.get(labname=labname)
  username=delete.username
  delete.delete()
  delete1=UserAccount.objects.get(username=username)
  delete1.delete()
  logins=Lab.objects.all()
  return render(request,'viewlab.html',{'labs':logins})

def updatelab(request,labname):
    uplab = Lab.objects.get(labname=labname)
    form = LabForm(request.POST, instance = uplab)
    if form.is_valid():
        form.save()
        logins=Lab.objects.all()
        return render(request,'viewlab.html',{'labs':logins})
    else:
        uplab = Lab.objects.get(labname=labname)
        return render(request,'editlab.html', {'logins':uplab})
    ###############################################################


def booknow(request,tid):
    username=request.session['username']
    return render(request,'booknow.html',{'tid':tid,'username':username})

def bookaction(request,tid):
    username=request.POST['username']
    date=request.POST['bdate']
    btime=request.POST['btime']
    paymethod=request.POST['paymethod']
    test=Addtest.objects.get(tid=tid)
    testname=test.tname
    us=Book.objects.create(username=username,tid=tid,bdate=date,paymethod=paymethod,btime=btime,tname=testname)
    data=UserAccount.objects.get(username=username)
    try: 
        us.save()
        con=Book.objects.filter(username=username,tid=tid,bdate=date)
        con1=Addtest.objects.get(tid=tid)
        rate=con1.rate

        b=Book.objects.get(username=username,tid=tid,bdate=date)
        bid=b.bid
        subject = 'Booking Succesfull'
        message = 'Dear {},\nTestname : {}\nLabname : {}\nBooking Date : {}\nBooking Time  : {}'.format(data.username,testname,con1.labname,date,btime)
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [data.email]
        send_mail(subject, message, from_email, recipient_list, fail_silently=True)
        if(paymethod=="Online-payment"):
            return render(request,'payment.html',{'profiles':con,'rate':rate,'bid':bid})
        else:
            billing=Book.objects.get(bid=bid)
            lab=Addtest.objects.get(tid=billing.tid)
            labname=lab.labname
            rate=lab.rate
            return render(request,'bill.html',{'labs': billing,'labname':labname,'rate':rate})
        


    
    except:
        errmsg='\ncannot book for same test in same date'
        return render(request,'booknow.html',{'errmsg':errmsg})

def payaction(request,bid):
    con=Book.objects.get(bid=bid)
    con.status=1
    con.save()
    billing=Book.objects.get(bid=bid)
    lab=Addtest.objects.get(tid=billing.tid)
    labname=lab.labname
    rate=lab.rate
    return render(request,'bill.html',{'labs': billing,'labname':labname,'rate':rate})
    

def viewbookings(request):
    bookings = Book.objects.all()
    booking_details = []
    for booking in bookings:
        test = Addtest.objects.filter(tname=booking.tname).first()
        booking_details.append({
            'tname': booking.tname,
            'labname': test.labname if test else '',
            'date': booking.bdate,
            'time': booking.btime,
            'status': booking.status,
        })
    return render(request, 'viewbookings.html', {'bookings': booking_details})






def bookdate(request):
    labname = request.session['labname']
    tests = Addtest.objects.filter(labname=labname)
    test_bookings = {}
    for test in tests:
        tname = test.tname
        date1 = date.today()
        bookings = Book.objects.filter(bdate=date1, tname=tname)
        if bookings:
            test_bookings[tname] = bookings
    return render(request, 'datebookingdetails.html', {'test_bookings': test_bookings})




# def bill(request,bid):
#     billing=Book.objects.all()
#     return render(request,'viewlab.html',{'labs': billing}) 
# 
def cstatus(request,bid):
    con=Book.objects.get(bid=bid)
    con.status=3
    con.save()
    return redirect('/bookdate')
#######################################################################################################################
def report(request,bid):
    con=Book.objects.get(bid=bid)
    tname=con.tname
    return render(request,'report.html',{'logins':con,'tname':tname})

def reportaction(request,bid):
    
    tname=request.POST['tname']
    tresult=request.POST['tresult']
    rrange=request.POST['rrange']
    rdate=request.POST['rdate']
    status=1

    lab1=Report.objects.create(bid=bid,tname=tname,tresult=tresult,rrange=rrange,rdate=rdate,status=status)
    book=Book.objects.get(bid=bid)
    data=UserAccount.objects.get(username=book.username)
 
    try:
        lab1.save()
        con=Book.objects.get(bid=bid)
        con.status=4
        con.save()
        subject = 'Report Generated'
        message = 'Dear {},\nYour report is generated, please download from the website'.format(data.username)
        from_email = settings.EMAIL_HOST_USER
        recipient_list = [data.email]
        send_mail(subject, message, from_email, recipient_list, fail_silently=False, auth_user=None, auth_password=None, connection=None, html_message=None)
       
        return redirect('/bookdate')
    except:
        errmsg='cannot add Report'
        return render(request,'/',{'errmsg':errmsg})
    

def viewhistory(request):

    username=request.session['username']
    con=Book.objects.filter(username=username,status=4)
    return render(request,'viewhistory.html',{'logins':con})
        


def viewreport(request,bid):

    username=request.session['username']
    boo=Book.objects.get(bid=bid)
    rep=Report.objects.get(bid=boo.bid)
    test=Addtest.objects.get(tid=boo.tid)
    labs=Lab.objects.get(labname=test.labname)
    user=UserAccount.objects.get(username=username)


    return render(request,'viewreport.html',{'book':boo,'report':rep,'test':test,'labs':labs,'user':user})













