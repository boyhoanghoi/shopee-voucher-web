from django.db import migrations, models


def seed_voucher_fields(apps, schema_editor):
    CouponLink = apps.get_model('links', 'CouponLink')
    for link in CouponLink.objects.all():
        category = (link.category or '').lower()
        title = link.title or ''
        text = f'{title} {category}'.lower()

        if 'free' in text or 'ship' in text or 'freeship' in text:
            style = 'freeship'
            discount = 'Free ship'
            subtitle = 'Giảm tối đa 500kđ'
        elif '80' in text:
            style = 'shopee'
            discount = 'Giảm 80kđ'
            subtitle = ''
        elif '100' in text:
            style = 'shopee'
            discount = 'Giảm 100kđ'
            subtitle = ''
        else:
            style = 'blue'
            discount = title[:120] or 'Mã ưu đãi'
            subtitle = ''

        link.voucher_style = style
        link.voucher_label = 'Số lượng có hạn'
        link.discount_text = discount
        link.discount_subtitle = subtitle
        link.min_spend = 'Đơn tối thiểu 0đ'
        link.valid_text = 'Có hiệu lực từ hôm nay'
        link.progress_percent = 68
        link.action_text = 'Mua ngay'
        link.save(update_fields=[
            'voucher_style', 'voucher_label', 'discount_text', 'discount_subtitle',
            'min_spend', 'valid_text', 'progress_percent', 'action_text'
        ])


class Migration(migrations.Migration):

    dependencies = [
        ('links', '0003_couponlink_image'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='couponlink',
            name='image',
        ),
        migrations.AddField(
            model_name='couponlink',
            name='voucher_style',
            field=models.CharField(choices=[('shopee', 'Shopee đỏ'), ('freeship', 'Free ship xanh'), ('blue', 'Xanh biển'), ('purple', 'Tím nổi bật')], default='shopee', max_length=30, verbose_name='Kiểu voucher'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='voucher_label',
            field=models.CharField(blank=True, default='Số lượng có hạn', max_length=80, verbose_name='Nhãn góc trên'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='discount_text',
            field=models.CharField(default='Giảm 100kđ', max_length=120, verbose_name='Dòng giảm chính'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='discount_subtitle',
            field=models.CharField(blank=True, default='', max_length=120, verbose_name='Dòng mô tả phụ'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='min_spend',
            field=models.CharField(default='Đơn tối thiểu 0đ', max_length=120, verbose_name='Điều kiện đơn tối thiểu'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='valid_text',
            field=models.CharField(default='Có hiệu lực từ hôm nay', max_length=120, verbose_name='Thời gian hiệu lực'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='progress_percent',
            field=models.PositiveSmallIntegerField(default=68, verbose_name='Thanh sắp hết (%)'),
        ),
        migrations.AddField(
            model_name='couponlink',
            name='action_text',
            field=models.CharField(default='Mua ngay', max_length=40, verbose_name='Chữ trên nút mở'),
        ),
        migrations.RunPython(seed_voucher_fields, migrations.RunPython.noop),
    ]
