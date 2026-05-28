from django.contrib import admin

from .models import CouponLink, ExpiredReport


@admin.register(CouponLink)
class CouponLinkAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'discount_text', 'voucher_style', 'status', 'priority', 'click_count', 'updated_at')
    list_filter = ('status', 'priority', 'category', 'voucher_style')
    search_fields = ('title', 'url', 'note', 'category', 'discount_text', 'min_spend')


@admin.register(ExpiredReport)
class ExpiredReportAdmin(admin.ModelAdmin):
    list_display = ('link_title', 'is_resolved', 'created_at', 'resolved_at')
    list_filter = ('is_resolved', 'created_at')
    search_fields = ('link_title', 'link_url', 'customer_note')
