from django.db import models

class Organization(models.Model):
    name = models.CharField(max_length=255, verbose_name="Назва організації")
    description = models.TextField(verbose_name="Опис діяльності")
    volunteer_count = models.PositiveIntegerField(default=0, verbose_name="Кількість волонтерів")

    def __str__(self):
        return self.name

class Project(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='projects')
    title = models.CharField(max_length=255, verbose_name="Назва проекту")
    goal = models.TextField(verbose_name="Мета проекту")

    def __str__(self):
        return self.title

class Resource(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='resources')
    name = models.CharField(max_length=100, verbose_name="Назва ресурсу")
    quantity = models.IntegerField(verbose_name="Кількість")

    def __str__(self):
        return self.name

class Donation(models.Model):
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, related_name='donations')
    title = models.CharField(max_length=255, verbose_name="Назва збору")
    target_amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цільова сума")
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0, verbose_name="Зібрано")
    description = models.TextField(verbose_name="Опис збору")

    def __str__(self):
        return f"{self.title} - {self.organization.name}"