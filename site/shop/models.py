from django.db import models

#  Модель для книг 
class Product(models.Model):
    title = models.CharField(max_length=500)
    price = models.CharField(max_length=100)
    date = models.CharField(max_length=100)
    category = models.CharField(max_length=100, null=True, blank=True)

    class Meta:
        managed = False  # Django не трогает таблицу, её наполняет парсер
        db_table = 'products'

    def __str__(self):
        return self.title


class Order(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя клиента")
    email = models.EmailField(verbose_name="Email для связи")
    genre = models.CharField(max_length=100, verbose_name="Желаемый жанр")
    message = models.TextField(verbose_name="Комментарий", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"

    def __str__(self):
        return f"Заявка от {self.name} на жанр {self.genre}"