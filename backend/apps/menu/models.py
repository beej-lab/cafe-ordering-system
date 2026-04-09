from django.db import models


class MenuItem(models.Model):
    CATEGORY_CHOICES = [
        # Drinks
        ('coffee', 'Coffee'),
        ('non-coffee', 'Non-Coffee'),
        ('tea', 'Tea'),
        ('coffee-frappe', 'Coffee Frappe'),
        ('non-coffee-frappe', 'Non-Coffee Frappe'),
        ('sea-salt-series', 'Sea Salt Series'),
        ('soda-refreshers', 'Soda Refreshers'),

        # Food
        ('meals', 'Meals'),
        ('snacks', 'Snacks'),
        ('pasta', 'Pasta'),
        ('desserts-and-pastries', 'Desserts and Pastries'),
    ]
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_available = models.BooleanField(default=True)
    order_count = models.PositiveIntegerField(default=0)
    premium_option = models.ManyToManyField('PremiumOptions', blank=True, related_name='menu_items')
    temperature_option = models.ManyToManyField('TemperatureOption', blank=True, related_name='menu_items')

    def __str__(self):
        return self.name
    
class PremiumOptions(models.Model):
    OPTION_TYPE_CHOICES = [
        ('oatmilk', 'Oat Milk'),
        ('strawberry', 'Extra Strawberry'),
        ('shot', 'Extra Shot'),
    ]
    option_type = models.CharField(max_length=20, choices=OPTION_TYPE_CHOICES)
    premium_option_price = models.DecimalField(max_digits=10, decimal_places=2, default=40.00)

    def __str__(self):
        return self.get_option_type_display()
    
class TemperatureOption(models.Model):
    TEMPERATURE_CHOICES = [
        ('hot', 'Hot'),
        ('iced', 'Iced'),
        ('blended', 'Blended'),
    ]
    temperature = models.CharField(max_length=20, choices=TEMPERATURE_CHOICES, default='hot')

    def __str__(self):
        return self.get_temperature_display()
    
class OrderStatus(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending')
        ('completed', 'Completed')
    ]
    #user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    def __str__(self):
        return f"Order {self.id} by {self.user.username}"

class OrderItem(models.Model):
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveIntegerField(default=1)
    premium_options = models.ManyToManyField(PremiumOptions, blank=True)
    temperature_option = models.ManyToManyField(TemperatureOption, blank=True)
    price_at_purchase = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)

    def __str__(self):
        return f"{self.menu_item.name} x {self.quantity}"
    

    
