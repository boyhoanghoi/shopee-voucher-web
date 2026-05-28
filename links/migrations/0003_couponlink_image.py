# Generated for voucher image upload support.

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('links', '0002_expiredreport'),
    ]

    operations = [
        migrations.AddField(
            model_name='couponlink',
            name='image',
            field=models.ImageField(blank=True, null=True, upload_to='coupon_images/', verbose_name='Hình voucher'),
        ),
    ]
