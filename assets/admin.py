from django.contrib import admin
from import_export import resources
from import_export.admin import ImportExportModelAdmin
from .models import Asset

# Resource class for import-export functionality
class AssetResource(resources.ModelResource):
    class Meta:
        model = Asset

# Register the Asset model with import-export support
@admin.register(Asset)
class AssetAdmin(ImportExportModelAdmin):
    resource_class = AssetResource
    list_display = ['asset_id', 'type', 'mode', 'brand', 'model', 'user', 'department','invoice_copy','approval_copy','handover_copy','asset_image','additional_doc']
    search_fields = ['asset_id', 'brand', 'model', 'user', 'department']
    list_filter = ['type']
    
    
from .models import Gmail

class GmailResource(resources.ModelResource):
    class Meta:
        model = Gmail

@admin.register(Gmail)
class GmailAdmin(ImportExportModelAdmin):
    resource_class = GmailResource
    list_display = ['gmail_id', 'user', 'department', 'date', 'password', 'recovery_ph']
    search_fields = ['gmail_id', 'user', 'department']
    list_filter = ['department']
    ordering = ['user']

from .models import SimCard

class SimCardResource(resources.ModelResource):
    class Meta:
        model = SimCard

@admin.register(SimCard)
class SimCardAdmin(ImportExportModelAdmin):
    resource_class = SimCardResource
    list_display = ['status', 'user', 'sim_number', 'sim_brand']
    search_fields = ['status', 'user', 'sim_number', 'sim_brand', ]
    list_filter = ['sim_brand']
    #ordering = ['user']