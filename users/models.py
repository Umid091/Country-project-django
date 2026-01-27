from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone # Faqat bitta timezone yetarli
from datetime import timedelta


class Users(AbstractUser):
    adress=models.CharField(max_length=100, null=True , blank=True)
    phone=models.CharField(max_length=13, null=True, blank=True)

    def __str__(self):
        return self.username



class EmailCode(models.Model):
    user=models.ForeignKey(Users, on_delete=models.CASCADE,related_name='email_codes')
    code=models.CharField(max_length=6)
    created_at=models.DateTimeField(auto_now_add=True)
    is_activated=models.BooleanField(default=False)
    expires_at=models.DateTimeField(null=True , blank=True)

    def save(self, *args, **kwargs):
        if not self.pk:
            self.expires_at = timezone.now() + timedelta(minutes=2)

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.user.username} uchun kod: {self.code}"











#
# from django.utils import timezone # Django-da timezone bilan ishlash tavsiya etiladi
#
# def save(self, *args, **kwargs):
#     # Agar kod birinchi marta yaratilayotgan bo'lsa (bazada hali yo'q bo'lsa)
#     if not self.pk:
#         self.expires_at = timezone.now() + timedelta(minutes=2)
#     super(EmailCode, self).save(*args, **kwargs)
#
# def check_is_expired(self):
#     # Hozirgi vaqt expires_at dan katta bo'lsa True qaytaradi (ya'ni muddati o'tgan)
#     return timezone.now() > self.expires_at




