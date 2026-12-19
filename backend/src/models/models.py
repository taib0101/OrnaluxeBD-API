from django.db import models
from django.contrib import admin
from src.utils import unique_id
from .base import BaseModel


class Role(BaseModel):

    role_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)
    role_name = models.CharField(max_length=100, unique=True, null=False)

    class Meta:
        abstract = False
        db_table = "roles"
        verbose_name = "Role" # it helps for djnago admin
        verbose_name_plural = "Role List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["role_id"], name="role_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["role_id"], name="unique_role_id"),
            models.UniqueConstraint(fields=["role_name"], name="unique_role_name"),
        ]


class User(BaseModel):

    user_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)

    # One to Many                   # on delete set null for parent data deletion                  # back_populates like sqlalchemy
    role = models.ForeignKey(
        Role, on_delete=models.SET_NULL, null=True, related_name="users")
    role_name = models.CharField(max_length=100, null=False)
    user_name = models.CharField(max_length=300, null=False)
    email = models.EmailField(max_length=300, unique=True, null=False)
    phone = models.CharField(max_length=11, unique=True, null=False)
    password = models.CharField(max_length=500)

    class Meta:
        abstract = False
        db_table = "users"
        verbose_name = "User"
        verbose_name_plural = "User List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user_id"], name="user_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["user_id"], name="unique_user_id"),
            models.UniqueConstraint(fields=["email"], name="unique_email_name"),
        ]


class Category(BaseModel):

    category_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)
    category_name = models.CharField(max_length=300, null=False)

    class Meta:
        abstract = False
        db_table = "categories"
        verbose_name = "Categories"
        verbose_name_plural = "Category List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["category_id"], name="category_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["category_name"], name="category_name"),
            models.UniqueConstraint(fields=["category_id"], name="unique_category_id"),
        ]


class Product(BaseModel):

    product_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)
    category = models.ForeignKey(
        Category, on_delete=models.SET_NULL, null=True, related_name="products")
    product_name = models.CharField(max_length=300, unique=False, null=False)
    category_name = models.CharField(max_length=300, unique=False, null=False)
    unique_code = models.CharField(max_length=100, unique=True, null=False)
    availability = models.BooleanField(default=True)
    total_price = models.FloatField()
    discount = models.FloatField()
    discount_price = models.FloatField()
    variant = models.JSONField(default=list, unique=False, null=False)

    class Meta:
        abstract = False
        db_table = "products"
        verbose_name = "Products"
        verbose_name_plural = "Product List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["product_id"], name="product_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["unique_code"], name="unique_code"),
            models.UniqueConstraint(fields=["product_id"], name="unique_product_id"),
        ]


class ProductImage(BaseModel):

    product_image_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, null=True, related_name="product_images")
    product_name = models.CharField(max_length=300, unique=False, null=False)
    image_string = models.CharField(max_length=300, unique=False, null=False)
    image_url = models.CharField(max_length=300, unique=False, null=False)
    bucket_string = models.CharField(max_length=300, unique=False, null=False)
    bucket_folder = models.CharField(max_length=300, unique=False, null=False)

    class Meta:
        abstract = False
        db_table = "product_images"
        verbose_name = "Product Images"
        verbose_name_plural = "Product Images List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["product_image_id"], name="product_image_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["product_image_id"], name="product_image_id"),
        ]


class Rating(BaseModel):

    rating_id = models.CharField(
        primary_key=True, default=unique_id, unique=True)
    product = models.ForeignKey(
        Product, on_delete=models.CASCADE, null=True, related_name="ratings")
    product_name = models.CharField(max_length=300, unique=False, null=False)
    rating_number = models.IntegerField(null=False)

    class Meta:
        abstract = False
        db_table = "ratings"
        verbose_name = "Ratings"
        verbose_name_plural = "Rating List"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["rating_id"], name="rating_id_idx"),
        ]
        constraints = [
            models.UniqueConstraint(fields=["rating_id"], name="rating_id"),
        ]