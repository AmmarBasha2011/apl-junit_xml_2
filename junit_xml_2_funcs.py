"""مولّد تلقائياً — مكتبة junit_xml_2 لـ APL.

مكتبة junit_xml_2 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية junit_xml_2، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUNIT_XML_2_FUNCS = {
    "جونيت_كسمل_2_إلى_كسمل_ريبورت_ملف": "junit_xml_2.to_xml_report_file",
    "جونيت_كسمل_2_إلى_كسمل_ريبورت_نص": "junit_xml_2.to_xml_report_string",
    "جونيت_كسمل_2_تيست_سويت": "junit_xml_2.TestSuite",
    "جونيت_كسمل_2_تيست_سويت_إلى_كسمل_نص": "junit_xml_2.TestSuite.to_xml_string",
    "جونيت_كسمل_2_تيست_سويت_إلى_ملف": "junit_xml_2.TestSuite.to_file",
    "جونيت_كسمل_2_تيست_سويت_بويلد_كسمل_دوك": "junit_xml_2.TestSuite.build_xml_doc",
    "جونيت_كسمل_2_تيست_كاس": "junit_xml_2.TestCase",
    "جونيت_كسمل_2_تيست_كاس_أضف_خطأ_معلومات": "junit_xml_2.TestCase.add_error_info",
    "جونيت_كسمل_2_تيست_كاس_أضف_سكيبيد_معلومات": "junit_xml_2.TestCase.add_skipped_info",
    "جونيت_كسمل_2_تيست_كاس_أضف_فيلور_معلومات": "junit_xml_2.TestCase.add_failure_info",
    "جونيت_كسمل_2_تيست_كاس_هل_خطأ": "junit_xml_2.TestCase.is_error",
    "جونيت_كسمل_2_تيست_كاس_هل_سكيبيد": "junit_xml_2.TestCase.is_skipped",
    "جونيت_كسمل_2_تيست_كاس_هل_فيلور": "junit_xml_2.TestCase.is_failure",
    "جونيت_كسمل_2_ديكود": "junit_xml_2.decode",
}

JUNIT_XML_2_CONSTS = {
    "جونيت_كسمل_2_PY2": "junit_xml_2.PY2",
}

IMPORT_MODULES = ['junit_xml_2']
IMPORT_CHECK = r"(?<![\w.])(?:junit_xml_2)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUNIT_XML_2_HELP = [
    "# junit_xml_2 - مكتبة junit_xml_2 للغة APL",
]

_JUNIT_XML_2_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _junit_xml_2_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUNIT_XML_2_CONSTS:
        return JUNIT_XML_2_CONSTS[word]
    if word in JUNIT_XML_2_FUNCS:
        return JUNIT_XML_2_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUNIT_XML_2_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUNIT_XML_2_TOKEN.sub(_junit_xml_2_replace, text)
