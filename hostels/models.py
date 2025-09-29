from django.db import models

class Hostel(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    city = models.CharField(max_length=100)
    rent_per_month = models.DecimalField(max_digits=10, decimal_places=2)
    rooms_available = models.IntegerField()
    contact = models.CharField(max_length=15)

    # Upgraded fields
    image = models.ImageField(upload_to='hostel_images/', blank=True, null=True)
    room_type = models.CharField(max_length=50, choices=[("Single", "Single"), ("Double", "Double"), ("Triple", "Triple")])
    ac_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    non_ac_price = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    self_cooking = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Facility(models.Model):
    hostel = models.ForeignKey(Hostel, related_name="facilities", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)   # e.g. WiFi, Laundry, Parking

    def __str__(self):
        return f"{self.hostel.name} - {self.name}"


class FoodMenu(models.Model):
    hostel = models.ForeignKey(Hostel, related_name="foodmenu", on_delete=models.CASCADE)
    day = models.CharField(
        max_length=20,
        choices=[("Monday", "Monday"), ("Tuesday", "Tuesday"), ("Wednesday", "Wednesday"),
                 ("Thursday", "Thursday"), ("Friday", "Friday"), ("Saturday", "Saturday"), ("Sunday", "Sunday")]
    )
    breakfast = models.CharField(max_length=200, blank=True, null=True)
    lunch = models.CharField(max_length=200, blank=True, null=True)
    dinner = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.hostel.name} - {self.day}"
