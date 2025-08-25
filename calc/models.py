from django.db import models

# Create your models here.

class Add_model(models.Model):

    num1=models.IntegerField()
    num2=models.IntegerField()
    Answer=models.IntegerField() 

class Sub_model(models.Model):

    num1=models.IntegerField()
    num2=models.IntegerField()
    Answer=models.IntegerField() 

class Div_model(models.Model):

    num1=models.IntegerField()
    num2=models.IntegerField()
    Answer=models.IntegerField() #use this 'Answer' saving data into the table

class Multiply_model(models.Model):

    num1=models.IntegerField()
    num2=models.IntegerField()
    Answer=models.IntegerField()   

class Area_triangle_model(models.Model): 

    numh=models.IntegerField()
    numb=models.IntegerField()
    Answer=models.IntegerField()      

class Area_circle_model(models.Model):

    num1=models.IntegerField()
    Answer=models.IntegerField()

    #cls_name and model_name must be different 


class employee_model(models.Model):
    emp_name=models.CharField(max_length=30)
    emp_email=models.CharField(max_length=20)
    emp_phone=models.IntegerField()
    emp_salary=models.FloatField() 

class film_model(models.Model):
    film_name=models.CharField(max_length=20)
    release_date=models.DateField()
    director_name=models.CharField(max_length=30) 


