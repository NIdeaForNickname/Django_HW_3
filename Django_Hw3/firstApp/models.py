import random

from django.db import models

# Create your models here.

class SomeData:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class SomeDataRepo:
    names = ["Name1", "Name2", "Name3", "Name4"]
    def get_data(self, id: int):
        return SomeData(self.names[random.randint(0,3)], random.randint(10, 100))