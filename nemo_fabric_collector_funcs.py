"""مولّد تلقائياً — مكتبة nemo_fabric_collector لـ APL.

مكتبة nemo_fabric_collector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nemo_fabric_collector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NEMO_FABRIC_COLLECTOR_FUNCS = {
    "نيمو_فابريك_كوليكتور_اب_إنشاء_اب": "nemo_fabric_collector.app.create_app",
    "نيمو_فابريك_كوليكتور_اب_اتوف": "nemo_fabric_collector.app.atof",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور": "nemo_fabric_collector.app.AtofCollector",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_أغلق": "nemo_fabric_collector.app.AtofCollector.close",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_اتاتش_تدفق": "nemo_fabric_collector.app.AtofCollector.attach_stream",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_ديتاتش_تدفق": "nemo_fabric_collector.app.AtofCollector.detach_stream",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_ديريجيستير": "nemo_fabric_collector.app.AtofCollector.deregister",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_راوت": "nemo_fabric_collector.app.AtofCollector.route",
    "نيمو_فابريك_كوليكتور_اب_اتوف_كوليكتور_ريجيستير": "nemo_fabric_collector.app.AtofCollector.register",
    "نيمو_فابريك_كوليكتور_اب_تدفق": "nemo_fabric_collector.app.stream",
    "نيمو_فابريك_كوليكتور_اب_ديريجيستير": "nemo_fabric_collector.app.deregister",
    "نيمو_فابريك_كوليكتور_اب_ريجيستير": "nemo_fabric_collector.app.register",
    "نيمو_فابريك_كوليكتور_اب_هيلثز": "nemo_fabric_collector.app.healthz",
    "نيمو_فابريك_كوليكتور_سيرفير_سيرف_كوليكتور": "nemo_fabric_collector.server.serve_collector",
}

NEMO_FABRIC_COLLECTOR_CONSTS = {
}

IMPORT_MODULES = ['nemo_fabric_collector', 'nemo_fabric_collector.app', 'nemo_fabric_collector.server']
IMPORT_CHECK = r"(?<![\w.])(?:nemo_fabric_collector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NEMO_FABRIC_COLLECTOR_HELP = [
    "# nemo_fabric_collector - مكتبة nemo_fabric_collector للغة APL",
]

_NEMO_FABRIC_COLLECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nemo_fabric_collector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NEMO_FABRIC_COLLECTOR_CONSTS:
        return NEMO_FABRIC_COLLECTOR_CONSTS[word]
    if word in NEMO_FABRIC_COLLECTOR_FUNCS:
        return NEMO_FABRIC_COLLECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NEMO_FABRIC_COLLECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NEMO_FABRIC_COLLECTOR_TOKEN.sub(_nemo_fabric_collector_replace, text)
