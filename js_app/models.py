from django.db import models
from django.utils.text import slugify
class Category(models.Model):
    category_name = models.CharField(max_length=100)

    def __str__(self):
        return self.category_name


class Avtor(models.Model):
    # Faqat ismi va familiyasi qoldi
    full_name = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name


class NewsSite(models.Model):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(Avtor, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='news_images/', blank=True, null=True) 
    created_at = models.DateTimeField(auto_now_add=True) 
    updated_at = models.DateTimeField(auto_now=True)    
    description = models.TextField(blank=True, null=True) 
    slug = models.SlugField(unique=True, blank=True, null=True)


    def __str__(self):
        return self.title
