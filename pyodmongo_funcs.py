"""مولّد تلقائياً — مكتبة pyodmongo لـ APL.

مكتبة pyodmongo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyodmongo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYODMONGO_FUNCS = {
    "بيودمونجو_كويريس_كويري_نص_جس_ريجيكس_إلى_بيثون": "pyodmongo.queries.query_string.js_regex_to_python",
    "بيودمونجو_كويريس_كويري_نص_ماونت_كويري_صفّي": "pyodmongo.queries.query_string.mount_query_filter",
    "بيودمونجو_كويريس_كويري_نص_هل_ينهيريتانك_من_دب_موديل": "pyodmongo.queries.query_string.is_inheritance_of_db_model",
    "بيودمونجو_كويريس_وبيراتورس_اند": "pyodmongo.queries.operators.and_",
    "بيودمونجو_كويريس_وبيراتورس_جت": "pyodmongo.queries.operators.gt",
    "بيودمونجو_كويريس_وبيراتورس_جت_2": "pyodmongo.queries.operators.gte",
    "بيودمونجو_كويريس_وبيراتورس_رتّب": "pyodmongo.queries.operators.sort",
    "بيودمونجو_كويريس_وبيراتورس_لت": "pyodmongo.queries.operators.lt",
    "بيودمونجو_كويريس_وبيراتورس_لت_2": "pyodmongo.queries.operators.lte",
    "بيودمونجو_كويريس_وبيراتورس_نص": "pyodmongo.queries.operators.text",
    "بيودمونجو_كويريس_وبيراتورس_نور": "pyodmongo.queries.operators.nor",
    "بيودمونجو_كويريس_وبيراتورس_ني": "pyodmongo.queries.operators.ne",
    "بيودمونجو_كويريس_وبيراتورس_نين": "pyodmongo.queries.operators.nin",
    "بيودمونجو_كويريس_وبيراتورس_ور": "pyodmongo.queries.operators.or_",
    "بيودمونجو_كويريس_وبيراتورس_يق": "pyodmongo.queries.operators.eq",
    "بيودمونجو_كويريس_وبيراتورس_يليم_طابق": "pyodmongo.queries.operators.elem_match",
    "بيودمونجو_كويريس_وبيراتورس_ين": "pyodmongo.queries.operators.in_",
}

PYODMONGO_CONSTS = {
    "بيودمونجو_فيرسيون_فيرسيون": "pyodmongo.version.VERSION",
}

IMPORT_MODULES = ['pyodmongo', 'pyodmongo.queries.operators', 'pyodmongo.queries.query_string', 'pyodmongo.version']
IMPORT_CHECK = r"(?<![\w.])(?:pyodmongo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYODMONGO_HELP = [
    "# pyodmongo - مكتبة pyodmongo للغة APL",
]

_PYODMONGO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyodmongo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYODMONGO_CONSTS:
        return PYODMONGO_CONSTS[word]
    if word in PYODMONGO_FUNCS:
        return PYODMONGO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYODMONGO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYODMONGO_TOKEN.sub(_pyodmongo_replace, text)
