# myapp/templatetags/jalali_tags.py
from django import template
from datetime import datetime
import jdatetime

register = template.Library()

@register.filter
def to_jalali(value):
    if not value:
        return ""
    if isinstance(value, datetime):

        gregorian_date = value.date()
        jalali_date = jdatetime.date.fromgregorian(date=gregorian_date)
        return jalali_date.strftime("%d %B %Y")
    return value