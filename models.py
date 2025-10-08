from django.db import models

class Departments(models.Model):
    dep_name=models.CharField(max_length=100)
    dep_description=models.TextField()

    def __str__(self):
        return self.dep_name
class Tutors(models.Model):
    tutor_name=models.CharField(max_length=255)
    tutor_spec=models.CharField(max_length=255)
    dep_name=models.ForeignKey(Departments, on_delete=models.CASCADE)
    tutor_img=models.ImageField(upload_to='tutors')

    def __str__(self):
        return self.tutor_name  + '(' + self.tutor_spec + ')'
class Booking(models.Model):
    s_name=models.CharField(max_length=255)
    s_phone=models.IntegerField()
    s_email=models.EmailField()
    tutor_name=models.ForeignKey(Tutors, on_delete=models.CASCADE)
    booking_date=models.DateField()
    booking_on=models.DateField(auto_now=True)