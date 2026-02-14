from django.db import models
from django.utils.text import slugify
from django.db.models import Avg, Count
from Accounts.models import CustomUser

# Create your models here.
class Category(models.Model):
    category_name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True, null=True, blank=True)
    category_image = models.ImageField(upload_to='categories')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    #slug হলো একটা URL-friendly version তোমার লেখা কোনো title বা name-এর।
    #"Mobile Phones & Accessories" ke url a /category/Mobile Phones & Accessories/ avabe convert kre 
    def save(self, *args, **kwarg):
        self.slug = slugify(self.category_name)
        super(Category, self).save(*args, **kwarg)

    #Django-তে কোনো object save করলে save() ফাংশন চলে। আমরা চাই,
    #যখনই নতুন কোনো category save হবে, তখন automatic ভাবে তার নাম থেকে slug তৈরি হয়ে যাক।
    
    def __str__(self) -> str:
        return self.category_name

class Product(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique = True, null=True, blank = True)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    discount_price = models.DecimalField(max_digits=8, decimal_places=2, blank=True, null=True)
    discount_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=0.00)
    stock = models.PositiveIntegerField()
    available = models.BooleanField(default=True)
    category = models.ForeignKey(Category, related_name="products", on_delete=models.CASCADE)
    unit = models.CharField(max_length=100, null = True, blank=True)
    rating = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def save(self, *args, **kwarg):
        self.slug = slugify(self.name)
        super(Product, self).save(*args, **kwarg)
    
    @property
    #@property ফাংশনকে variable-এর মতো বানিয়ে দেয়।
    def discount_price(self):
        return self.price*(1-self.discount_percentage/100)
    
    @property
    def savings(self):
        return self.price-self.discount_price
    
    def get_discounted_price(self):
        if self.discount_price:
            return self.discount_price
        else:
            return self.price
        
    class Meta:
        ordering = ('-created_at',)
    
    def __str__(self):
        return self.name

    def averageReview(self):
        reviews = Review.objects.filter(product=self, status= True).aggregate(average=Avg('rating'))
        avg = 0
        if reviews['average'] is not None:
            avg = float(reviews['average'])
        self.rating = avg
        return avg
    
    def CountReview(self):
        reviews = Review.objects.filter(product=self, status= True).aggregate(count = Count(id))
        count = 0
        if reviews['count'] is not None:
            count = int(reviews['count'])
            return count


class ProductImage(models.Model):
    product = models.ForeignKey(Product, related_name='images', on_delete=models.CASCADE)
    image = models.ImageField(upload_to='products/images')

    def __str__(self):
        return f"Image for {self.product.name}"


class Review(models.Model):
    product = models.ForeignKey(Product, related_name='review', on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='user')
    rating = models.FloatField()
    review = models.TextField(null=True, blank=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Review by {self.user.username} for {self.product.name}"
