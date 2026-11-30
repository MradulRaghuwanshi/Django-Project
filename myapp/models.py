import uuid
import qrcode
from django.db import models
from django.core.files import File
from io import BytesIO
from django.utils import timezone


class Type(models.Model):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Item(models.Model):
    name = models.CharField(max_length=200)
    type = models.ForeignKey(Type, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=100)
    available = models.BooleanField(default=True)
    unique_number = models.CharField(max_length=100, unique=True, blank=True)
    qrcode = models.ImageField(upload_to='qrcodes/', blank=True, null=True)
    image = models.ImageField(upload_to='items/', blank=True, null=True)
    description = models.TextField(blank=True)
    features = models.TextField(blank=True)
    restock_dates = models.TextField(blank=True)
    expiry_days = models.IntegerField(default=30)

    def save(self, *args, **kwargs):
        if not self.unique_number:
            # Generate a unique number
            self.unique_number = str(uuid.uuid4().int)[:10]  # You can customize this

        # Generate QR code
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        qr.add_data(self.unique_number)
        qr.make(fit=True)

        # Create an image from the QR code instance
        img = qr.make_image(fill='black', back_color='white')

        # Save the image in a BytesIO buffer
        buffer = BytesIO()
        img.save(buffer, 'PNG')
        file_name = f'{self.unique_number}.png'

        # Save the image to the qrcode field
        self.qrcode.save(file_name, File(buffer), save=False)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Customer(models.Model):
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=200, blank=True)
    total_spent = models.DecimalField(max_digits=12, decimal_places=2, default=0)

    def __str__(self):
        return self.email


class Order(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    email_id = models.EmailField(blank=True)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, null=True, blank=True)
    order_id = models.CharField(max_length=100, unique=True, blank=True)
    code = models.CharField(max_length=100, unique=True, blank=True)
    reviewed = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.order_id:
            self.order_id = str(uuid.uuid4().int)[:12]
        if not self.code:
            self.code = str(uuid.uuid4().int)[:8]
        super().save(*args, **kwargs)


class Receipt(models.Model):
    receipt_id = models.CharField(max_length=100, unique=True, blank=True)
    total_tax = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_bill = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    orders = models.ManyToManyField(Order, related_name='receipts')

    def save(self, *args, **kwargs):
        if not self.receipt_id:
            self.receipt_id = str(uuid.uuid4().int)[:12]
        super().save(*args, **kwargs)


class Review(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True, blank=True)
    review_text = models.TextField(blank=True)
    reply_text = models.TextField(blank=True)
    review_comments = models.TextField(blank=True)
    rating = models.IntegerField(default=0)
    stars = models.IntegerField(default=0)
    created_at = models.DateTimeField(default=timezone.now)


class worker(models.Model):
    worker_id = models.CharField(max_length=100, unique=True)
    username = models.CharField(max_length=200, unique=True, blank=True)
    name = models.CharField(max_length=200)
    password = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='workers/', blank=True, null=True)
    embedding = models.TextField(blank=True)
    face_encodings = models.BinaryField(null=True, blank=True)


class Ticket(models.Model):
    ticket_id = models.CharField(max_length=100, unique=True, blank=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, null=True, blank=True)
    item = models.ForeignKey(Item, on_delete=models.CASCADE, null=True, blank=True)
    associates = models.ManyToManyField(worker, related_name='tickets', blank=True)
    assigned = models.BooleanField(default=False)
    done = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.ticket_id:
            self.ticket_id = str(uuid.uuid4().int)[:10]
        super().save(*args, **kwargs)
