from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    dependencies = [
        ('links', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='ExpiredReport',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('link_title', models.CharField(max_length=180, verbose_name='Tên link lúc báo')),
                ('link_url', models.URLField(max_length=600, verbose_name='URL lúc báo')),
                ('customer_note', models.CharField(blank=True, max_length=255, verbose_name='Ghi chú của khách')),
                ('is_resolved', models.BooleanField(default=False, verbose_name='Đã xử lý')),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now, verbose_name='Thời gian báo')),
                ('resolved_at', models.DateTimeField(blank=True, null=True, verbose_name='Thời gian xử lý')),
                ('coupon_link', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='expired_reports', to='links.couponlink', verbose_name='Link được báo hết mã')),
            ],
            options={
                'verbose_name': 'Thông báo hết mã',
                'verbose_name_plural': 'Thông báo hết mã',
                'ordering': ['is_resolved', '-created_at'],
            },
        ),
    ]
