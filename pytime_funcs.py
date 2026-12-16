"""مولّد تلقائياً — مكتبة pytime لـ APL.

مكتبة pytime للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytime، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTIME_FUNCS = {
    "بيتيم_بيتيم_تيميستامبس": "pytime.pytime.timestamps",
    "بيتيم_بيتيم_سترتوتيم": "pytime.pytime.strtotime",
    "بيتيم_بيتيم_شيفت": "pytime.pytime.shift",
    "بيتيم_بيتيم_ميكروتيم": "pytime.pytime.microtime",
    "بيتيم_بيتيم_نوم": "pytime.pytime.sleep",
    "بيتيم_بيتيم_وقت_فورمات": "pytime.pytime.time_format",
    "بيتيم_بيتيم_وقت_نو_فورمات": "pytime.pytime.time_now_format",
}

PYTIME_CONSTS = {
}

IMPORT_MODULES = ['pytime', 'pytime.pytime']
IMPORT_CHECK = r"(?<![\w.])(?:pytime)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTIME_HELP = [
    "# pytime - مكتبة pytime للغة APL",
]

_PYTIME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytime_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTIME_CONSTS:
        return PYTIME_CONSTS[word]
    if word in PYTIME_FUNCS:
        return PYTIME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTIME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTIME_TOKEN.sub(_pytime_replace, text)
