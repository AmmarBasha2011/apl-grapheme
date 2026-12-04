"""مولّد تلقائياً — مكتبة grapheme لـ APL.

مكتبة grapheme للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية grapheme، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHEME_FUNCS = {
    "جرافيم_ابي_جرافيم_لينجثس": "grapheme.api.grapheme_lengths",
    "جرافيم_ابي_جرافيميس": "grapheme.api.graphemes",
    "جرافيم_ابي_ساف_قسّم_فهرس": "grapheme.api.safe_split_index",
    "جرافيم_ابي_ستارتسويث": "grapheme.api.startswith",
    "جرافيم_ابي_شريحة": "grapheme.api.slice",
    "جرافيم_ابي_طول": "grapheme.api.length",
    "جرافيم_ابي_يحتوي": "grapheme.api.contains",
    "جرافيم_ابي_يندسويث": "grapheme.api.endswith",
    "جرافيم_جرافيم_بروبيرتي_جمّع_جرافيم_بروبيرتي_جمّع": "grapheme.grapheme_property_group.GraphemePropertyGroup",
    "جرافيم_جرافيم_بروبيرتي_جمّع_جلب_جمّع": "grapheme.grapheme_property_group.get_group",
    "جرافيم_جرافيم_بروبيرتي_جمّع_جلب_جمّع_ورد": "grapheme.grapheme_property_group.get_group_ord",
    "جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود": "grapheme.grapheme_property_group.ContainerNode",
    "جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود_أضف": "grapheme.grapheme_property_group.ContainerNode.add",
    "جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود_جلب_قيمة": "grapheme.grapheme_property_group.ContainerNode.get_value",
    "جرافيم_جرافيم_بروبيرتي_جمّع_ليف_نود": "grapheme.grapheme_property_group.LeafNode",
    "جرافيم_جرافيم_بروبيرتي_جمّع_ليف_نود_جلب_قيمة": "grapheme.grapheme_property_group.LeafNode.get_value",
    "جرافيم_فيندير_FSM": "grapheme.finder.FSM",
    "جرافيم_فيندير_FSM_افتراضي": "grapheme.finder.FSM.default",
    "جرافيم_فيندير_FSM_افتراضي_التالي_حالة": "grapheme.finder.FSM.default_next_state",
    "جرافيم_فيندير_FSM_بريبيند": "grapheme.finder.FSM.prepend",
    "جرافيم_فيندير_FSM_ري": "grapheme.finder.FSM.ri",
    "جرافيم_فيندير_FSM_كر": "grapheme.finder.FSM.cr",
    "جرافيم_فيندير_FSM_لف_ور_كونترول": "grapheme.finder.FSM.lf_or_control",
    "جرافيم_فيندير_FSM_هانجول_ل": "grapheme.finder.FSM.hangul_l",
    "جرافيم_فيندير_FSM_هانجول_لف_ور_ف": "grapheme.finder.FSM.hangul_lv_or_v",
    "جرافيم_فيندير_FSM_هانجول_لفت_ور_ت": "grapheme.finder.FSM.hangul_lvt_or_t",
    "جرافيم_فيندير_FSM_يموجي": "grapheme.finder.FSM.emoji",
    "جرافيم_فيندير_FSM_يموجي_زجو": "grapheme.finder.FSM.emoji_zjw",
    "جرافيم_فيندير_بريك_بوسيبيليتي": "grapheme.finder.BreakPossibility",
    "جرافيم_فيندير_جرافيم_مكرر": "grapheme.finder.GraphemeIterator",
    "جرافيم_فيندير_جلب_آخر_سيرتين_بريك_فهرس": "grapheme.finder.get_last_certain_break_index",
    "جرافيم_فيندير_جلب_بريك_بوسيبيليتي": "grapheme.finder.get_break_possibility",
}

GRAPHEME_CONSTS = {
    "جرافيم_ابي_ونيكود_فيرسيون": "grapheme.api.UNICODE_VERSION",
    "جرافيم_جرافيم_بروبيرتي_جمّع_كومون_OTHER_GROUP_CHARS": "grapheme.grapheme_property_group.COMMON_OTHER_GROUP_CHARS",
    "جرافيم_ونيكود_فيرسيون": "grapheme.UNICODE_VERSION",
}

IMPORT_MODULES = ['grapheme', 'grapheme.api', 'grapheme.finder', 'grapheme.grapheme_property_group']
IMPORT_CHECK = r"(?<![\w.])(?:grapheme)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHEME_HELP = [
    "# grapheme - مكتبة grapheme للغة APL",
]

_GRAPHEME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _grapheme_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHEME_CONSTS:
        return GRAPHEME_CONSTS[word]
    if word in GRAPHEME_FUNCS:
        return GRAPHEME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHEME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHEME_TOKEN.sub(_grapheme_replace, text)
