from django.db import models

class Weather_table(models.Model):
    city_name = models.CharField(max_length=100)       # matches 'city_name' in your view
    temperature = models.FloatField(null=True, blank=True)  # matches 'temperature'
    description = models.CharField(max_length=255, null=True, blank=True)  # matches 'description'

    def __str__(self):
        return self.city_name
   
    
  

