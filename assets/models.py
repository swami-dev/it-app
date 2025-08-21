from django.db import models

from django.contrib import admin

admin.site.site_header = "IT - RAMDOOT GROUP"
admin.site.site_title = "IT Admin Portal"
admin.site.index_title = "Welcome IT Admin"


class Asset(models.Model):
    asset_id = models.CharField(max_length=100, unique=True)  # Now plain text
    type = models.CharField(max_length=100, default='Unknown')
    mode = models.CharField(max_length=100, default='Unknown')
    brand = models.CharField(max_length=100, default='Generic')
    model = models.CharField(max_length=100, default='Unknown Model')
    specification = models.TextField(default='N/A')
    service_tag = models.CharField(max_length=100, default='000000')
    os_version = models.CharField(max_length=100, default='Unknown OS', blank=True)
    user = models.CharField(max_length=100, default='Unassigned', blank=True)
    department = models.CharField(max_length=100, default='Unassigned', blank=True)
    remarks = models.TextField(default='', blank=True)
    #image = models.ImageField(blank=True)
    invoice_copy = models.FileField(upload_to='invoice_copy/', blank=True)
    approval_copy = models.FileField(upload_to='approval_copy/', blank=True)
    handover_copy = models.FileField(upload_to='handover_copy/', blank=True)
    asset_image = models.ImageField(upload_to='asset_image/', blank=True)
    additional_doc = models.FileField(upload_to='pdfs/', blank=True)

    def __str__(self):
        return f"{self.asset_id} - {self.brand} {self.model}"



class Gmail(models.Model):
    gmail_id = models.CharField(max_length=100, unique=True)  # e.g., full Gmail address
    #date = models.CharField(max_length=100)  # Consider using DateField if possible
    #date = models.CharField(null=True, blank=True)  # changed from CharField to DateField
    date = models.CharField(max_length=100, null=True, blank=True)
    password = models.CharField(max_length=100)
    recovery_ph = models.CharField(max_length=100, blank=True)
    recovery_email = models.CharField(max_length=100, default='srrpltd2008@gmail.com', blank=True)
    user = models.CharField(max_length=100)
    department = models.CharField(max_length=100, default='Unassigned', blank=True)
    remarks = models.TextField(default='', blank=True)

    def __str__(self):
        return f"{self.gmail_id} - {self.user}"


class SimCard(models.Model):
    status = models.CharField(max_length=100 )
    #date = models.CharField(max_length=100)  # Consider using DateField if possible
    #date = models.CharField(null=True, blank=True)  # changed from CharField to DateField
    user = models.CharField(max_length=100, blank=True)
    date = models.CharField(max_length=100, null=True, blank=True)
    sim_number = models.CharField(max_length=100, unique=True)
    sim_brand = models.CharField(max_length=100)
    
    #recovery_email = models.CharField(max_length=100, default='srrpltd2008@gmail.com', blank=True)
    user_type = models.CharField(max_length=100, default='New / Existing',)
    department = models.CharField(max_length=100, default='Unassigned', blank=True)
    remarks = models.TextField(default='', blank=True)

    def __str__(self):
        return f"{self.status} - {self.user}"
    


class Purchase(models.Model):
    vendor = models.CharField(max_length=50 )
    invoice_number = models.CharField(max_length=100, unique=True)
    user = models.CharField(max_length=100, blank=True)
    date = models.CharField(max_length=100, null=True, blank=True)
    sim_brand = models.CharField(max_length=100)
    user_type = models.CharField(max_length=100, default='New / Existing',)
    department = models.CharField(max_length=100, default='Unassigned', blank=True)
    remarks = models.TextField(default='', blank=True)

    def __str__(self):
        return f"{self.vendor} - {self.user}"
    


