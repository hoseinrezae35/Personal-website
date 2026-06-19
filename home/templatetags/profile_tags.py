from django import template
from ..models import Profile

register = template.Library()


@register.inclusion_tag('include/footer.html')
def show_profile_footer():
    profile_tag = Profile.objects.get(name='admin')
    return {'profile_tag': profile_tag}

@register.inclusion_tag('include/header.html')
def show_profile_header():
    profile_tag = Profile.objects.get(name='admin')
    return {'profile_tag': profile_tag}


@register.inclusion_tag('include/mobile-Menu.html')
def show_profile_mobile_menu():
    profile_tag = Profile.objects.get(name='admin')
    return {'profile_tag': profile_tag}