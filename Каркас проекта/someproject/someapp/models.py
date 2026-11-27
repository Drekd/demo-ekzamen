from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator

class UserWithPhone(AbstractUser):
    last_name = models.CharField('Фамилия', max_length=150, blank=True)
    first_name = models.CharField('Имя', max_length=150, blank=True)
    birth_date = models.DateField('Дата рождения', null=True, blank=True)
    email = models.EmailField('E-mail', unique=True, blank=True, null=True)
    phone = models.CharField(
        "Номер телефона", max_length=15,
        validators=[RegexValidator(r'^(\+7|8)\d{10}$', 'Формат: +7XXXXXXXXXX или 8XXXXXXXXXX')]
    )

class Course(models.Model):
    name = models.CharField('Название', max_length=255)
    description = models.TextField('Описание', blank=True)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    image = models.ImageField('Изображение', upload_to='courses/', blank=True, null=True)

    def __str__(self):
        return self.name

class Request(models.Model):
    STATUS_CHOICES = (
        ('Новая', 'Новая'),
        ('Идет обучение', 'Идет обучение'),
        ('Обучение завершено', 'Обучение завершено'),
    )
    
    user = models.ForeignKey(UserWithPhone, on_delete=models.CASCADE, verbose_name='Пользователь')
    
    transport = models.CharField('Вид транспорта', max_length=50, choices=(
        ('Катер', 'Катер'),
        ('Круизный лайнер', 'Круизный лайнер'),
        ('Яхта', 'Яхта'),
    ))
    start_date = models.DateField('Дата начала обучения')
    payment_method = models.CharField('Оплата', max_length=50, choices=(
        ('Наличные', 'Наличные'),
        ('Карта', 'Банковская карта'),
        ('Онлайн', 'Онлайн-перевод'),
    ))
    status = models.CharField('Статус', max_length=50, choices=STATUS_CHOICES, default='Новая')
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)
    
    review = models.TextField('Отзыв', blank=True, null=True)

    def __str__(self):
        return f'Заявка {self.id} - {self.transport}'