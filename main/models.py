from django.db import models

class Talaba(models.Model):
    name = models.CharField(max_length=255)
    group = models.CharField(max_length=255)
    year = models.PositiveSmallIntegerField()
    books_quantity = models.PositiveSmallIntegerField()

    def __str__(self):
        return f"{self.name}"

class Muallif(models.Model):
    name = models.CharField(max_length=255)
    gender = models.CharField(max_length=20, choices=(('erkak', 'erkak'), ('ayol', 'ayol')))
    birthdate = models.DateField()
    books_quantity = models.PositiveSmallIntegerField()
    alive = models.BooleanField(default=False)

    def __str__(self):
        return self.name

class Kitob(models.Model):
    name = models.CharField(max_length=255)
    genre = models.CharField(max_length=255)
    page = models.PositiveSmallIntegerField()
    author = models.ForeignKey(Muallif, on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Admin(models.Model):
    name = models.CharField(max_length=255)
    work_time = models.TimeField()

    def __str__(self):
        return self.name

class Record(models.Model):
    student = models.ForeignKey(Talaba, on_delete=models.CASCADE)
    book = models.ForeignKey(Kitob, on_delete=models.CASCADE)
    Admin = models.ForeignKey(Admin, on_delete=models.CASCADE)
    received_date = models.DateTimeField()
    given_date= models.DateTimeField()

    def __str__(self):
        return self.student.name