"""مولّد تلقائياً — مكتبة psychro_table لـ APL.

مكتبة psychro_table للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psychro_table، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSYCHRO_TABLE_FUNCS = {
    "بسيتشرو_تابل_كور_جلب_كنون_ديوبوينت": "psychro_table.core.get_known_dewpoint",
    "بسيتشرو_تابل_كور_راوند_هالف_وب": "psychro_table.core.round_half_up",
    "بسيتشرو_تابل_كور_كالك_فروم_دري_ويت": "psychro_table.core.calc_from_dry_wet",
    "بسيتشرو_تابل_كور_كالكولات_ديوبوينت_تيمبيراتور": "psychro_table.core.calculate_dewpoint_temperature",
    "بسيتشرو_تابل_كور_كالكولات_ساتوراتيون_فابور_بريسور": "psychro_table.core.calculate_saturation_vapor_pressure",
    "بسيتشرو_تابل_كور_كالكولات_فابور_بريسور": "psychro_table.core.calculate_vapor_pressure",
}

PSYCHRO_TABLE_CONSTS = {
    "بسيتشرو_تابل_كور_A": "psychro_table.core.A",
    "بسيتشرو_تابل_كور_افتراضي_بريسور": "psychro_table.core.DEFAULT_PRESSURE",
}

IMPORT_MODULES = ['psychro_table', 'psychro_table.core']
IMPORT_CHECK = r"(?<![\w.])(?:psychro_table)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSYCHRO_TABLE_HELP = [
    "# psychro_table - مكتبة psychro_table للغة APL",
]

_PSYCHRO_TABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _psychro_table_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSYCHRO_TABLE_CONSTS:
        return PSYCHRO_TABLE_CONSTS[word]
    if word in PSYCHRO_TABLE_FUNCS:
        return PSYCHRO_TABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSYCHRO_TABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSYCHRO_TABLE_TOKEN.sub(_psychro_table_replace, text)
