"""مولّد تلقائياً — مكتبة codacy لـ APL.

مكتبة codacy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codacy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODACY_FUNCS = {
    "كوداسي_ريبورتير_بارس_ريبورت_ملف": "codacy.reporter.parse_report_file",
    "كوداسي_ريبورتير_جلب_جيت_ديريكتوري": "codacy.reporter.get_git_directory",
    "كوداسي_ريبورتير_جلب_جيت_ريفيسيون_هاش": "codacy.reporter.get_git_revision_hash",
    "كوداسي_ريبورتير_جينيرات_فيلينام": "codacy.reporter.generate_filename",
    "كوداسي_ريبورتير_شغّل": "codacy.reporter.run",
    "كوداسي_ريبورتير_ميرج_اند_راوند_ريبورتس": "codacy.reporter.merge_and_round_reports",
    "كوداسي_ريبورتير_وبلود_ريبورت": "codacy.reporter.upload_report",
    "كوداسي_مين": "codacy.main",
}

CODACY_CONSTS = {
    "كوداسي_ريبورتير_BAD_ريكويست": "codacy.reporter.BAD_REQUEST",
    "كوداسي_ريبورتير_MAX_ريتريس": "codacy.reporter.MAX_RETRIES",
    "كوداسي_ريبورتير_URL": "codacy.reporter.URL",
    "كوداسي_ريبورتير_افتراضي_ريبورت_FILE": "codacy.reporter.DEFAULT_REPORT_FILE",
    "كوداسي_ريبورتير_كوداسي_BASE_API_URL": "codacy.reporter.CODACY_BASE_API_URL",
}

IMPORT_MODULES = ['codacy', 'codacy.reporter']
IMPORT_CHECK = r"(?<![\w.])(?:codacy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODACY_HELP = [
    "# codacy - مكتبة codacy للغة APL",
]

_CODACY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codacy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODACY_CONSTS:
        return CODACY_CONSTS[word]
    if word in CODACY_FUNCS:
        return CODACY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODACY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODACY_TOKEN.sub(_codacy_replace, text)
