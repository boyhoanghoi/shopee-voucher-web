from django.conf import settings
from django.contrib import messages
from django.db.models import Q
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import CouponLink, ExpiredReport

CATEGORIES = [
    'Mã hôm nay',
    'Mã 100k',
    'Mã 80k',
    'Freeship',
    'Link dự phòng',
    'Link hôm qua',
]


def normalize_url(url: str) -> str:
    value = (url or '').strip()
    if not value:
        return value
    if value.startswith(('http://', 'https://')):
        return value
    return f'https://{value}'


def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.session.get('link_hub_admin'):
            messages.warning(request, 'Bạn cần đăng nhập admin trước.')
            return redirect('manage_login')
        return view_func(request, *args, **kwargs)
    return wrapper


def index(request):
    q = (request.GET.get('q') or '').strip()
    selected_category = (request.GET.get('category') or '').strip()

    links = CouponLink.objects.all()

    if selected_category:
        links = links.filter(category=selected_category)

    if q:
        links = links.filter(
            Q(title__icontains=q)
            | Q(category__icontains=q)
            | Q(note__icontains=q)
            | Q(discount_text__icontains=q)
            | Q(discount_subtitle__icontains=q)
            | Q(min_spend__icontains=q)
        )

    all_categories = list(
        CouponLink.objects.order_by('category')
        .values_list('category', flat=True)
        .distinct()
    )

    active_count = CouponLink.objects.filter(status=CouponLink.STATUS_ACTIVE).count()

    return render(
        request,
        'links/index.html',
        {
            'links': links,
            'categories': all_categories or CATEGORIES,
            'active_count': active_count,
            'selected_category': selected_category,
            'q': q,
        },
    )


def open_link(request, pk):
    link = get_object_or_404(CouponLink, pk=pk)
    CouponLink.objects.filter(pk=pk).update(click_count=link.click_count + 1)
    return HttpResponseRedirect(link.url)


@require_POST
def report_expired(request, pk):
    link = get_object_or_404(CouponLink, pk=pk)
    note = (request.POST.get('customer_note') or '').strip()

    ExpiredReport.objects.create(
        coupon_link=link,
        link_title=link.title,
        link_url=link.url,
        customer_note=note,
    )

    messages.success(request, 'Đã báo hết mã cho admin rồi ạ. Em sẽ kiểm tra và đổi link mới sớm nhất.')
    return redirect('index')


def manage_login(request):
    if request.session.get('link_hub_admin'):
        return redirect('manage_links')

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        password = (request.POST.get('password') or '').strip()

        expected_username = str(settings.ADMIN_USERNAME or '').strip()
        expected_password = str(settings.ADMIN_PASSWORD or '').strip()

        if username == expected_username and password == expected_password:
            request.session['link_hub_admin'] = True
            request.session['link_hub_admin_username'] = username
            messages.success(request, 'Đã đăng nhập admin.')
            return redirect('manage_links')

        messages.error(request, 'Tên đăng nhập hoặc mật khẩu chưa đúng, vui lòng thử lại.')

    return render(request, 'links/manage_login.html')


def manage_logout(request):
    request.session.pop('link_hub_admin', None)
    request.session.pop('link_hub_admin_username', None)
    messages.success(request, 'Đã đăng xuất admin.')
    return redirect('index')

from django.http import JsonResponse

def ping(request):
    return JsonResponse({"status": "ok"})
@admin_required
def manage_links(request):
    editing_link = None
    edit_id = request.GET.get('edit')

    if edit_id:
        editing_link = get_object_or_404(CouponLink, pk=edit_id)

    if request.method == 'POST':
        link_id = request.POST.get('link_id')
        title = (request.POST.get('title') or '').strip()
        url = normalize_url(request.POST.get('url'))
        category = (request.POST.get('category') or 'Mã hôm nay').strip()
        note = (request.POST.get('note') or '').strip()
        status = request.POST.get('status') or CouponLink.STATUS_ACTIVE
        priority = bool(request.POST.get('priority'))
        voucher_style = request.POST.get('voucher_style') or CouponLink.STYLE_SHOPEE
        voucher_label = (request.POST.get('voucher_label') or '').strip()
        discount_text = (request.POST.get('discount_text') or '').strip()
        discount_subtitle = (request.POST.get('discount_subtitle') or '').strip()
        min_spend = (request.POST.get('min_spend') or '').strip()
        valid_text = (request.POST.get('valid_text') or '').strip()
        action_text = (request.POST.get('action_text') or '').strip() or 'Mua ngay'

        try:
            progress_percent = int(request.POST.get('progress_percent') or 68)
        except ValueError:
            progress_percent = 68
        progress_percent = max(0, min(progress_percent, 100))

        if not title or not url or not discount_text:
            messages.error(request, 'Vui lòng nhập đủ tên hiển thị, link Shopee và dòng giảm chính.')
            return redirect('manage_links')

        payload = {
            'title': title,
            'url': url,
            'category': category,
            'note': note,
            'status': status,
            'priority': priority,
            'voucher_style': voucher_style,
            'voucher_label': voucher_label or 'Số lượng có hạn',
            'discount_text': discount_text,
            'discount_subtitle': discount_subtitle,
            'min_spend': min_spend or 'Đơn tối thiểu 0đ',
            'valid_text': valid_text or 'Có hiệu lực từ hôm nay',
            'progress_percent': progress_percent,
            'action_text': action_text,
        }

        if link_id:
            link = get_object_or_404(CouponLink, pk=link_id)
            for field, value in payload.items():
                setattr(link, field, value)
            link.save()
            messages.success(request, 'Đã lưu thay đổi voucher.')
        else:
            CouponLink.objects.create(**payload)
            messages.success(request, 'Đã thêm voucher mới.')

        return redirect('manage_links')

    links = CouponLink.objects.all()
    reports = ExpiredReport.objects.select_related('coupon_link').all()[:30]
    new_report_count = ExpiredReport.objects.filter(is_resolved=False).count()

    return render(
        request,
        'links/manage_links.html',
        {
            'links': links,
            'categories': CATEGORIES,
            'voucher_styles': CouponLink.VOUCHER_STYLE_CHOICES,
            'editing_link': editing_link,
            'reports': reports,
            'new_report_count': new_report_count,
        },
    )


@require_POST
@admin_required
def toggle_link_status(request, pk):
    link = get_object_or_404(CouponLink, pk=pk)
    link.status = CouponLink.STATUS_EXPIRED if link.status == CouponLink.STATUS_ACTIVE else CouponLink.STATUS_ACTIVE
    link.save(update_fields=['status', 'updated_at'])
    messages.success(request, 'Đã cập nhật trạng thái link.')
    return redirect('manage_links')


@require_POST
@admin_required
def delete_link(request, pk):
    link = get_object_or_404(CouponLink, pk=pk)
    link.delete()
    messages.success(request, 'Đã xóa link.')
    return redirect('manage_links')


@require_POST
@admin_required
def resolve_report(request, pk):
    report = get_object_or_404(ExpiredReport, pk=pk)
    report.is_resolved = True
    report.resolved_at = timezone.now()
    report.save(update_fields=['is_resolved', 'resolved_at'])
    messages.success(request, 'Đã đánh dấu thông báo là đã xử lý.')
    return redirect('manage_links')


@require_POST
@admin_required
def expire_reported_link(request, pk):
    report = get_object_or_404(ExpiredReport, pk=pk)
    if report.coupon_link:
        report.coupon_link.status = CouponLink.STATUS_EXPIRED
        report.coupon_link.save(update_fields=['status', 'updated_at'])

    report.is_resolved = True
    report.resolved_at = timezone.now()
    report.save(update_fields=['is_resolved', 'resolved_at'])
    messages.success(request, 'Đã đánh dấu link hết mã và xử lý thông báo.')
    return redirect('manage_links')


@require_POST
@admin_required
def delete_report(request, pk):
    report = get_object_or_404(ExpiredReport, pk=pk)
    report.delete()
    messages.success(request, 'Đã xóa thông báo hết mã.')
    return redirect('manage_links')
