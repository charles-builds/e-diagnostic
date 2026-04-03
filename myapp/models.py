from django.db import models
class UserAccount(models.Model):
    username=models.CharField(max_length=50,primary_key=True)
    password=models.CharField(max_length=50)
    role=models.CharField(max_length=50,default='user',blank=True)
    firstname=models.CharField(max_length=50)
    lastname=models.CharField(max_length=50)
    mobile=models.CharField(max_length=20)
    email=models.EmailField(default='')
    status=models.IntegerField(default=0,blank=True)
    
    class Meta:
        db_table="useraccount"

class Addtest(models.Model):
    tid=models.AutoField(primary_key=True,auto_created=True)
    tname=models.CharField(max_length=50)
    tdes=models.CharField(max_length=200)
    labname=models.CharField(max_length=50,default='')
    rate=models.CharField(max_length=50,default='')
    status=models.IntegerField(default=0,blank=True)
    class Meta:
        db_table="Addtest"

class Lab(models.Model):
    
    labname=models.CharField(max_length=50)
    location=models.CharField(max_length=50,default='')
    address =models.CharField(max_length=200,default='')
    mobile=models.CharField(max_length=20,default='')
    email=models.EmailField(default='')
    username=models.CharField(max_length=50,default='')
    class Meta:
        db_table="lab"
class Book(models.Model):
   
    bid=models.AutoField(primary_key=True,auto_created=True)
    username=models.CharField(max_length=50,default='')
    tid=models.IntegerField(default='')
    tname=models.CharField(max_length=50,default='')
    bdate=models.DateField()
    paymethod = models.CharField(max_length=20, blank=True, null=True)
    btime = models.CharField(max_length=20,  blank=True, null=True)
    status=models.IntegerField(default=0,blank=True)
    
    class Meta:
        db_table="book"

class Report(models.Model):
    rid=models.AutoField(primary_key=True,auto_created=True)
    bid=models.IntegerField(default='')
    tname=models.CharField(max_length=50,default='')
    tresult=models.CharField(max_length=100,default='')
    rrange=models.CharField(max_length=50,default='')
    rdate=models.DateField()
    status=models.IntegerField(default=0,blank=True)

    class Meta:
        db_table="report"
