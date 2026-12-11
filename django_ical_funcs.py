"""مولّد تلقائياً — مكتبة django_ical لـ APL.

مكتبة django_ical للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية django_ical، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_ICAL_FUNCS = {
    "دجانجو_يكال_عروض_I_كال_فيد": "django_ical.views.ICalFeed",
    "دجانجو_يكال_عروض_I_كال_فيد_عنصر_تيميستامب": "django_ical.views.ICalFeed.item_timestamp",
    "دجانجو_يكال_عروض_I_كال_فيد_عنصر_يكسترا_كوارجس": "django_ical.views.ICalFeed.item_extra_kwargs",
    "دجانجو_يكال_عروض_I_كال_فيد_فيد_يكسترا_كوارجس": "django_ical.views.ICalFeed.feed_extra_kwargs",
    "دجانجو_يكال_عروض_I_كال_فيد_ميثود": "django_ical.views.ICalFeed.method",
    "دجانجو_يكال_فيدجينيراتور_I_كال_20_فيد": "django_ical.feedgenerator.ICal20Feed",
    "دجانجو_يكال_فيدجينيراتور_I_كال_20_فيد_اكتب": "django_ical.feedgenerator.ICal20Feed.write",
    "دجانجو_يكال_فيدجينيراتور_I_كال_20_فيد_اكتب_عناصر": "django_ical.feedgenerator.ICal20Feed.write_items",
    "دجانجو_يكال_فيدجينيراتور_أضف_اتاتشمينتس": "django_ical.feedgenerator.add_attachments",
    "دجانجو_يكال_فيدجينيراتور_يملك_باراميتيرس": "django_ical.feedgenerator.has_parameters",
    "دجانجو_يكال_وتيلس_بويلد_رول": "django_ical.utils.build_rrule",
    "دجانجو_يكال_وتيلس_بويلد_رول_فروم_داتيوتيل_رول": "django_ical.utils.build_rrule_from_dateutil_rrule",
    "دجانجو_يكال_وتيلس_بويلد_رول_فروم_ريكورينسيس_رول": "django_ical.utils.build_rrule_from_recurrences_rrule",
    "دجانجو_يكال_وتيلس_بويلد_رول_فروم_نص": "django_ical.utils.build_rrule_from_text",
}

DJANGO_ICAL_CONSTS = {
}

IMPORT_MODULES = ['django_ical', 'django_ical.feedgenerator', 'django_ical.utils', 'django_ical.views']
IMPORT_CHECK = r"(?<![\w.])(?:django_ical)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_ICAL_HELP = [
    "# django_ical - مكتبة django_ical للغة APL",
]

_DJANGO_ICAL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_ical_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_ICAL_CONSTS:
        return DJANGO_ICAL_CONSTS[word]
    if word in DJANGO_ICAL_FUNCS:
        return DJANGO_ICAL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_ICAL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_ICAL_TOKEN.sub(_django_ical_replace, text)
