from django.db import models


class Phone(models.Model):
    # создаём модель Phone с полями id, name, price, image, release_date, lte_exists и slug. Поле id — должно быть основным ключом модели.
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=10, decimal_places=1)
    image = models.ImageField(upload_to='phones')
