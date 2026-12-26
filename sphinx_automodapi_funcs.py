"""مولّد تلقائياً — مكتبة sphinx_automodapi لـ APL.

مكتبة sphinx_automodapi للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_automodapi، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_AUTOMODAPI_FUNCS = {
    "مكتبة_اوتودوك_ينهانسيمينتس_سيتوب": "sphinx_automodapi.autodoc_enhancements.setup",
    "مكتبة_اوتودوك_ينهانسيمينتس_نوع_وبجيكت_اترجيتير": "sphinx_automodapi.autodoc_enhancements.type_object_attrgetter",
    "مكتبة_اوتومودابي_اوتومودابي_ريبلاك": "sphinx_automodapi.automodapi.automodapi_replace",
    "مكتبة_اوتومودابي_بروسيس_اوتومودابي": "sphinx_automodapi.automodapi.process_automodapi",
    "مكتبة_اوتومودابي_سيتوب": "sphinx_automodapi.automodapi.setup",
    "مكتبة_اوتومودسوم_اوتومودسوم": "sphinx_automodapi.automodsumm.Automodsumm",
    "مكتبة_اوتومودسوم_اوتومودسوم_إلى_اوتوسوماري_أسطر": "sphinx_automodapi.automodsumm.automodsumm_to_autosummary_lines",
    "مكتبة_اوتومودسوم_اوتومودسوم_جلب_عناصر": "sphinx_automodapi.automodsumm.Automodsumm.get_items",
    "مكتبة_اوتومودسوم_اوتومودسوم_شغّل": "sphinx_automodapi.automodsumm.Automodsumm.run",
    "مكتبة_اوتومودسوم_اوتومودياجرام": "sphinx_automodapi.automodsumm.Automoddiagram",
    "مكتبة_اوتومودسوم_اوتومودياجرام_شغّل": "sphinx_automodapi.automodsumm.Automoddiagram.run",
    "مكتبة_اوتومودسوم_باتشيد_جينيرات_دوت": "sphinx_automodapi.automodsumm.patched_generate_dot",
    "مكتبة_اوتومودسوم_بروسيس_اوتومودسوم_جينيراتيون": "sphinx_automodapi.automodsumm.process_automodsumm_generation",
    "مكتبة_اوتومودسوم_جينيرات_اوتومودسوم_دوكس": "sphinx_automodapi.automodsumm.generate_automodsumm_docs",
    "مكتبة_اوتومودسوم_سيتوب": "sphinx_automodapi.automodsumm.setup",
    "مكتبة_سمارت_ريسولفير_بروسيس_دوكسترينج": "sphinx_automodapi.smart_resolver.process_docstring",
    "مكتبة_سمارت_ريسولفير_سيتوب": "sphinx_automodapi.smart_resolver.setup",
    "مكتبة_سمارت_ريسولفير_ميرج_مابينج": "sphinx_automodapi.smart_resolver.merge_mapping",
    "مكتبة_سمارت_ريسولفير_ميسينج_ريفيرينك_هاندلير": "sphinx_automodapi.smart_resolver.missing_reference_handler",
    "مكتبة_وتيلس_جد_اوتوسوماري_ين_أسطر_فور_اوتومودسوم": "sphinx_automodapi.utils.find_autosummary_in_lines_for_automodsumm",
    "مكتبة_وتيلس_جد_مود_وبجس": "sphinx_automodapi.utils.find_mod_objs",
    "مكتبة_وتيلس_جلب_وبجيكت_نوع": "sphinx_automodapi.utils.get_object_type",
    "مكتبة_وتيلس_كلينوب_وهيتيسباك": "sphinx_automodapi.utils.cleanup_whitespace",
}

SPHINX_AUTOMODAPI_CONSTS = {
    "مكتبة_اوتومودسوم_سفينكس_LT_8_2": "sphinx_automodapi.automodsumm.SPHINX_LT_8_2",
    "مكتبة_اوتومودسوم_سفينكس_LT_9": "sphinx_automodapi.automodsumm.SPHINX_LT_9",
    "مكتبة_سمارت_ريسولفير_سفينكس_LT_9": "sphinx_automodapi.smart_resolver.SPHINX_LT_9",
    "مكتبة_وتيلس_SPACE_نيولين": "sphinx_automodapi.utils.SPACE_NEWLINE",
    "مكتبة_وتيلس_تريبل_نيولين": "sphinx_automodapi.utils.TRIPLE_NEWLINE",
    "مكتبة_وتيلس_داوبل_نيولين": "sphinx_automodapi.utils.DOUBLE_NEWLINE",
    "مكتبة_وتيلس_سفينكس_LT_9": "sphinx_automodapi.utils.SPHINX_LT_9",
    "مكتبة_وتيلس_سينجل_نيولين": "sphinx_automodapi.utils.SINGLE_NEWLINE",
}

IMPORT_MODULES = ['sphinx_automodapi', 'sphinx_automodapi.autodoc_enhancements', 'sphinx_automodapi.automodapi', 'sphinx_automodapi.automodsumm', 'sphinx_automodapi.smart_resolver', 'sphinx_automodapi.utils']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_automodapi)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_AUTOMODAPI_HELP = [
    "# sphinx_automodapi - مكتبة sphinx_automodapi للغة APL",
]

_SPHINX_AUTOMODAPI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_automodapi_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_AUTOMODAPI_CONSTS:
        return SPHINX_AUTOMODAPI_CONSTS[word]
    if word in SPHINX_AUTOMODAPI_FUNCS:
        return SPHINX_AUTOMODAPI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_AUTOMODAPI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_AUTOMODAPI_TOKEN.sub(_sphinx_automodapi_replace, text)
