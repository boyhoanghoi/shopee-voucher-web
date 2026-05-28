from django.db import models
from django.utils import timezone


class CouponLink(models.Model):
    STATUS_ACTIVE = 'active'
    STATUS_EXPIRED = 'expired'

    STATUS_CHOICES = [
        (STATUS_ACTIVE, 'Còn dùng'),
        (STATUS_EXPIRED, 'Đã hết'),
    ]

    STYLE_SHOPEE = 'shopee'
    STYLE_FREESHIP = 'freeship'
    STYLE_BLUE = 'blue'
    STYLE_PURPLE = 'purple'

    VOUCHER_STYLE_CHOICES = [
        (STYLE_SHOPEE, 'Shopee đỏ'),
        (STYLE_FREESHIP, 'Free ship xanh'),
        (STYLE_BLUE, 'Xanh biển'),
        (STYLE_PURPLE, 'Tím nổi bật'),
    ]

    title = models.CharField('Tên hiển thị', max_length=180)
    url = models.URLField('Link Shopee', max_length=600)
    category = models.CharField('Nhóm mã', max_length=80, default='Mã hôm nay')
    note = models.TextField('Ghi chú nội bộ / phụ đề', blank=True)

    voucher_style = models.CharField(
        'Kiểu voucher',
        max_length=30,
        choices=VOUCHER_STYLE_CHOICES,
        default=STYLE_SHOPEE,
    )
    voucher_label = models.CharField('Nhãn góc trên', max_length=80, default='Số lượng có hạn', blank=True)
    discount_text = models.CharField('Dòng giảm chính', max_length=120, default='Giảm 100kđ')
    discount_subtitle = models.CharField('Dòng mô tả phụ', max_length=120, blank=True, default='')
    min_spend = models.CharField('Điều kiện đơn tối thiểu', max_length=120, default='Đơn tối thiểu 0đ')
    valid_text = models.CharField('Thời gian hiệu lực', max_length=120, default='Có hiệu lực từ hôm nay')
    progress_percent = models.PositiveSmallIntegerField('Thanh sắp hết (%)', default=68)
    action_text = models.CharField('Chữ trên nút mở', max_length=40, default='Mua ngay')

    status = models.CharField('Trạng thái', max_length=20, choices=STATUS_CHOICES, default=STATUS_ACTIVE)
    priority = models.BooleanField('Ưu tiên', default=False)
    click_count = models.PositiveIntegerField('Lượt mở', default=0)
    created_at = models.DateTimeField('Ngày tạo', default=timezone.now)
    updated_at = models.DateTimeField('Ngày cập nhật', auto_now=True)

    class Meta:
        ordering = ['-priority', '-updated_at', '-created_at']
        verbose_name = 'Link mã Shopee'
        verbose_name_plural = 'Link mã Shopee'

    def __str__(self):
        return self.title

    @property
    def brand_text(self):
        if self.voucher_style == self.STYLE_FREESHIP:
            return 'FREE SHIP'
        return 'SHOPEE'


class ExpiredReport(models.Model):
    coupon_link = models.ForeignKey(
        CouponLink,
        verbose_name='Link được báo hết mã',
        related_name='expired_reports',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
    )
    link_title = models.CharField('Tên link lúc báo', max_length=180)
    link_url = models.URLField('URL lúc báo', max_length=600)
    customer_note = models.CharField('Ghi chú của khách', max_length=255, blank=True)
    is_resolved = models.BooleanField('Đã xử lý', default=False)
    created_at = models.DateTimeField('Thời gian báo', default=timezone.now)
    resolved_at = models.DateTimeField('Thời gian xử lý', null=True, blank=True)

    class Meta:
        ordering = ['is_resolved', '-created_at']
        verbose_name = 'Thông báo hết mã'
        verbose_name_plural = 'Thông báo hết mã'

    def __str__(self):
        return f'Báo hết mã: {self.link_title}'
