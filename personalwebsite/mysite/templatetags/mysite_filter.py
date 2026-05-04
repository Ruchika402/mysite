from django import template

register = template.Library()

@register.filter(name='truncate_bio')
def truncate_bio(value, limit=150):
    """Truncate bio text without cutting words"""
    if not value:
        return ""
    if len(value) <= limit:
        return value
    return value[:limit].rsplit(' ', 1)[0] + '...'

@register.filter(name='default_avatar')
def default_avatar(value):
    """Return default image if none provided"""
    if value:
        return value
    return '/static/portfolio/images/default-avatar.png'