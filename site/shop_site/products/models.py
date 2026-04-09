from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название")
    current_price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Текущая цена")
    old_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, verbose_name="Старая цена")
    url = models.URLField(verbose_name="Ссылка")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")

    @property
    def discount(self):
        if self.old_price and self.old_price > self.current_price:
            return self.old_price - self.current_price
        return 0

    def __str__(self):
        return self.title