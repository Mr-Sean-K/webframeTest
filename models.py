from django.db import models


class Salesperson(models.Model):
    salesperson_id = models.AutoField(primary_key=True, db_column="Salesperson_ID")
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)

    class Meta:
        db_table = "salesperson"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Customer(models.Model):
    customer_id = models.AutoField(primary_key=True, db_column="Customer_ID")
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, blank=True)
    city = models.CharField(max_length=100, blank=True)
    state_province = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)

    class Meta:
        db_table = "customer"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Car(models.Model):
    car_id = models.AutoField(primary_key=True, db_column="Car_ID")
    serial_number = models.CharField(max_length=64, unique=True)
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    colour = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    for_sale = models.BooleanField(default=True)

    class Meta:
        db_table = "car"

    def __str__(self):
        return f"{self.year} {self.make} {self.model} ({self.serial_number})"


class SalesInvoice(models.Model):
    invoice_id = models.AutoField(primary_key=True, db_column="Invoice_ID")
    invoice_number = models.CharField(max_length=50, unique=True)
    date = models.DateField()
    car = models.OneToOneField(
        Car,
        on_delete=models.PROTECT,
        related_name="sales_invoice",
        db_column="Car_ID",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="sales_invoices",
        db_column="Customer_ID",
    )
    salesperson = models.ForeignKey(
        Salesperson,
        on_delete=models.PROTECT,
        related_name="sales_invoices",
        db_column="Salesperson_ID",
    )

    class Meta:
        db_table = "sales_invoice"

    def __str__(self):
        return self.invoice_number


class Mechanic(models.Model):
    mechanic_id = models.AutoField(primary_key=True, db_column="Mechanic_ID")
    last_name = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)

    class Meta:
        db_table = "mechanic"

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Service(models.Model):
    service_id = models.AutoField(primary_key=True, db_column="Service_ID")
    service_name = models.CharField(max_length=120)
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        db_table = "service"

    def __str__(self):
        return self.service_name


class ServiceTicket(models.Model):
    service_ticket_id = models.AutoField(primary_key=True, db_column="Service_Ticket_ID")
    service_ticket_number = models.CharField(max_length=50, unique=True)
    car = models.ForeignKey(
        Car,
        on_delete=models.PROTECT,
        related_name="service_tickets",
        db_column="Car_ID",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="service_tickets",
        db_column="Customer_ID",
    )
    date_received = models.DateField()
    comments = models.TextField(blank=True)
    date_returned_to_customer = models.DateField(null=True, blank=True)

    class Meta:
        db_table = "service_ticket"

    def __str__(self):
        return self.service_ticket_number

