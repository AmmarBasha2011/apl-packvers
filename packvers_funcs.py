"""مولّد تلقائياً — مكتبة packvers لـ APL.

مكتبة packvers للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية packvers، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PACKVERS_FUNCS = {
    "باكفيرس_تاجس_بارس_تاج": "packvers.tags.parse_tag",
    "باكفيرس_تاجس_بلاتفورم_تاجس": "packvers.tags.platform_tags",
    "باكفيرس_تاجس_تاج": "packvers.tags.Tag",
    "باكفيرس_تاجس_جينيريك_تاجس": "packvers.tags.generic_tags",
    "باكفيرس_تاجس_سيس_تاجس": "packvers.tags.sys_tags",
    "باكفيرس_تاجس_كبيثون_تاجس": "packvers.tags.cpython_tags",
    "باكفيرس_تاجس_كومباتيبل_تاجس": "packvers.tags.compatible_tags",
    "باكفيرس_تاجس_ماك_بلاتفورمس": "packvers.tags.mac_platforms",
    "باكفيرس_تاجس_ينتيربريتير_اسم": "packvers.tags.interpreter_name",
    "باكفيرس_تاجس_ينتيربريتير_فيرسيون": "packvers.tags.interpreter_version",
    "باكفيرس_ريكويريمينتس_ريكويريمينت": "packvers.requirements.Requirement",
    "باكفيرس_ريكويريمينتس_ينفاليد_ريكويريمينت": "packvers.requirements.InvalidRequirement",
    "باكفيرس_سبيسيفيرس_أساس_سبيسيفير": "packvers.specifiers.BaseSpecifier",
    "باكفيرس_سبيسيفيرس_أساس_سبيسيفير_صفّي": "packvers.specifiers.BaseSpecifier.filter",
    "باكفيرس_سبيسيفيرس_أساس_سبيسيفير_يحتوي": "packvers.specifiers.BaseSpecifier.contains",
    "باكفيرس_سبيسيفيرس_سبيسيفير": "packvers.specifiers.Specifier",
    "باكفيرس_سبيسيفيرس_سبيسيفير_ضبط": "packvers.specifiers.SpecifierSet",
    "باكفيرس_سبيسيفيرس_سبيسيفير_ضبط_صفّي": "packvers.specifiers.SpecifierSet.filter",
    "باكفيرس_سبيسيفيرس_سبيسيفير_ضبط_يحتوي": "packvers.specifiers.SpecifierSet.contains",
    "باكفيرس_سبيسيفيرس_ليجاسي_سبيسيفير": "packvers.specifiers.LegacySpecifier",
    "باكفيرس_سبيسيفيرس_ينفاليد_سبيسيفير": "packvers.specifiers.InvalidSpecifier",
    "باكفيرس_فيرسيون_بارس": "packvers.version.parse",
    "باكفيرس_فيرسيون_فيرسيون": "packvers.version.Version",
    "باكفيرس_فيرسيون_ليجاسي_فيرسيون": "packvers.version.LegacyVersion",
    "باكفيرس_فيرسيون_ينفاليد_فيرسيون": "packvers.version.InvalidVersion",
    "باكفيرس_ماركيرس_افتراضي_ينفيرونمينت": "packvers.markers.default_environment",
    "باكفيرس_ماركيرس_فاريابل": "packvers.markers.Variable",
    "باكفيرس_ماركيرس_فاريابل_سيرياليز": "packvers.markers.Variable.serialize",
    "باكفيرس_ماركيرس_فورمات_فول_فيرسيون": "packvers.markers.format_full_version",
    "باكفيرس_ماركيرس_قيمة": "packvers.markers.Value",
    "باكفيرس_ماركيرس_قيمة_سيرياليز": "packvers.markers.Value.serialize",
    "باكفيرس_ماركيرس_ماركير": "packvers.markers.Marker",
    "باكفيرس_ماركيرس_ماركير_يفالوات": "packvers.markers.Marker.evaluate",
    "باكفيرس_ماركيرس_نود": "packvers.markers.Node",
    "باكفيرس_ماركيرس_نود_سيرياليز": "packvers.markers.Node.serialize",
    "باكفيرس_ماركيرس_وب": "packvers.markers.Op",
    "باكفيرس_ماركيرس_وب_سيرياليز": "packvers.markers.Op.serialize",
    "باكفيرس_ماركيرس_ونديفينيد": "packvers.markers.Undefined",
    "باكفيرس_ماركيرس_ونديفينيد_كومباريسون": "packvers.markers.UndefinedComparison",
    "باكفيرس_ماركيرس_ونديفينيد_ينفيرونمينت_اسم": "packvers.markers.UndefinedEnvironmentName",
    "باكفيرس_ماركيرس_ينفاليد_ماركير": "packvers.markers.InvalidMarker",
    "باكفيرس_وتيلس_بارس_سديست_فيلينام": "packvers.utils.parse_sdist_filename",
    "باكفيرس_وتيلس_بارس_وهيل_فيلينام": "packvers.utils.parse_wheel_filename",
    "باكفيرس_وتيلس_كانونيكاليز_اسم": "packvers.utils.canonicalize_name",
    "باكفيرس_وتيلس_كانونيكاليز_فيرسيون": "packvers.utils.canonicalize_version",
    "باكفيرس_وتيلس_ينفاليد_سديست_فيلينام": "packvers.utils.InvalidSdistFilename",
    "باكفيرس_وتيلس_ينفاليد_وهيل_فيلينام": "packvers.utils.InvalidWheelFilename",
}

PACKVERS_CONSTS = {
    "باكفيرس_فيرسيون_فيرسيون_باتيرن": "packvers.version.VERSION_PATTERN",
}

IMPORT_MODULES = ['packvers', 'packvers.markers', 'packvers.requirements', 'packvers.specifiers', 'packvers.tags', 'packvers.utils', 'packvers.version']
IMPORT_CHECK = r"(?<![\w.])(?:packvers)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PACKVERS_HELP = [
    "# packvers - مكتبة packvers للغة APL",
]

_PACKVERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _packvers_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PACKVERS_CONSTS:
        return PACKVERS_CONSTS[word]
    if word in PACKVERS_FUNCS:
        return PACKVERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PACKVERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PACKVERS_TOKEN.sub(_packvers_replace, text)
