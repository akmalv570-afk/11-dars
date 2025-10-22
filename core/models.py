from django.db import models

class Xodim(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    position = models.CharField()
    salary = models.DecimalField(max_digits=10,decimal_places=2)
    join_date = models.DateTimeField(auto_now_add=True)
    city = models.CharField()
    department = models.CharField(choices=[
        ('IT','IT Department'),
        ('HR','HR Department'),
        ('Study','Study Department'),
        ('Sales','Sales Department')
    ],default='Study')

    def __str__(self):
        return self.name

