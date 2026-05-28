# Generated manually for the starter package
from django.db import migrations, models
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name='CouponLink',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=180, verbose_name='Tên hiển thị')),
                ('url', models.URLField(max_length=600, verbose_name='Link Shopee')),
                ('category', models.CharField(default='Mã hôm nay', max_length=80, verbose_name='Nhóm mã')),
                ('note', models.TextField(blank=True, verbose_name='Ghi chú')),
                ('status', models.CharField(choices=[('active', 'Còn dùng'), ('expired', 'Đã hết')], default='active', max_length=20, verbose_name='Trạng thái')),
                ('priority', models.BooleanField(default=False, verbose_name='Ưu tiên')),
                ('click_count', models.PositiveIntegerField(default=0, verbose_name='Lượt mở')),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now, verbose_name='Ngày tạo')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Ngày cập nhật')),
            ],
            options={
                'verbose_name': 'Link mã Shopee',
                'verbose_name_plural': 'Link mã Shopee',
                'ordering': ['-priority', '-updated_at', '-created_at'],
            },
        ),
    ]
