from django.db import models

class Case(models.Model):
    case_type = models.CharField(max_length=100)
    case_number = models.CharField(max_length=100)
    court_name = models.CharField(max_length=200,default="Unknown Court")
    year = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    raw_response = models.TextField()

    def __str__(self):
        return f"{self.case_type} - {self.case_number}"

class CourtQueryLog(models.Model):
    case_type = models.CharField(max_length=100)
    case_number = models.CharField(max_length=100)
    court_name = models.CharField(max_length=200,default="Unknown Court")
    year = models.IntegerField()
    timestamp = models.DateTimeField(auto_now_add=True)
    raw_response = models.TextField()
