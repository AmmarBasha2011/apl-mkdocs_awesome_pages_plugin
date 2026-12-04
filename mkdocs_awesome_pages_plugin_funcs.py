"""مولّد تلقائياً — مكتبة mkdocs_awesome_pages_plugin لـ APL.

مكتبة mkdocs_awesome_pages_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_awesome_pages_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_AWESOME_PAGES_PLUGIN_FUNCS = {
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin",
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين_عند_إعداد": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin.on_config",
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين_عند_فيليس": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin.on_files",
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين_عند_ناف": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin.on_nav",
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_ناف_بلوجين_وردير": "mkdocs_awesome_pages_plugin.plugin.NavPluginOrder",
    "مكدوكس_اويسوم_باجيس_بلوجين_خيارات_خيارات": "mkdocs_awesome_pages_plugin.options.Options",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_دوبليكات_ريست_عنصر_خطأ": "mkdocs_awesome_pages_plugin.meta.DuplicateRestItemError",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ريست_عنصر_قائمة": "mkdocs_awesome_pages_plugin.meta.RestItemList",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ريست_عنصر_قائمة_ألحق": "mkdocs_awesome_pages_plugin.meta.RestItemList.append",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ريست_نوع": "mkdocs_awesome_pages_plugin.meta.RestType",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا": "mkdocs_awesome_pages_plugin.meta.Meta",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_تري_حمّل_فروم_فيليس": "mkdocs_awesome_pages_plugin.meta.Meta.try_load_from_files",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_حمّل_فروم": "mkdocs_awesome_pages_plugin.meta.Meta.load_from",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ناف_ريست_عنصر": "mkdocs_awesome_pages_plugin.meta.MetaNavRestItem",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ناف_ريست_عنصر_مطابقات": "mkdocs_awesome_pages_plugin.meta.MetaNavRestItem.matches",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ناف_ريست_عنصر_هل_ريست": "mkdocs_awesome_pages_plugin.meta.MetaNavRestItem.is_rest",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ناف_عنصر": "mkdocs_awesome_pages_plugin.meta.MetaNavItem",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ناف_عنصر_فروم_يامل": "mkdocs_awesome_pages_plugin.meta.MetaNavItem.from_yaml",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_اويسوم_نافيجاتيون": "mkdocs_awesome_pages_plugin.navigation.AwesomeNavigation",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_اويسوم_نافيجاتيون_إلى_مكدوكس": "mkdocs_awesome_pages_plugin.navigation.AwesomeNavigation.to_mkdocs",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_تيتل_ين_روت_يملك_نو_يفيكت": "mkdocs_awesome_pages_plugin.navigation.TitleInRootHasNoEffect",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_جلب_حسب_نوع": "mkdocs_awesome_pages_plugin.navigation.get_by_type",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_فيرتوال_سيكتيون": "mkdocs_awesome_pages_plugin.navigation.VirtualSection",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_ناف_ينتري_نوت_فاوند": "mkdocs_awesome_pages_plugin.navigation.NavEntryNotFound",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_نافيجاتيون_ميتا": "mkdocs_awesome_pages_plugin.navigation.NavigationMeta",
    "مكدوكس_اويسوم_باجيس_بلوجين_نافيجاتيون_هيد_ين_روت_يملك_نو_يفيكت": "mkdocs_awesome_pages_plugin.navigation.HideInRootHasNoEffect",
    "مكدوكس_اويسوم_باجيس_بلوجين_وتيلس_اربط_باثس": "mkdocs_awesome_pages_plugin.utils.join_paths",
    "مكدوكس_اويسوم_باجيس_بلوجين_وتيلس_باسينام": "mkdocs_awesome_pages_plugin.utils.basename",
    "مكدوكس_اويسوم_باجيس_بلوجين_وتيلس_ديرنام": "mkdocs_awesome_pages_plugin.utils.dirname",
    "مكدوكس_اويسوم_باجيس_بلوجين_وتيلس_كد": "mkdocs_awesome_pages_plugin.utils.cd",
    "مكدوكس_اويسوم_باجيس_بلوجين_وتيلس_نورمباث": "mkdocs_awesome_pages_plugin.utils.normpath",
}

MKDOCS_AWESOME_PAGES_PLUGIN_CONSTS = {
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين_REST_بلاسيهولدير": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin.REST_PLACEHOLDER",
    "مكدوكس_اويسوم_باجيس_بلوجين_بلوجين_اويسوم_باجيس_بلوجين_افتراضي_META_فيلينام": "mkdocs_awesome_pages_plugin.plugin.AwesomePagesPlugin.DEFAULT_META_FILENAME",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_HIDE_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.HIDE_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_NAV_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.NAV_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_ASC": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_ASC",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_BY_TITLE": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_BY_TITLE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_BY_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_BY_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_BY_فيلينام": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_BY_FILENAME",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_DESC": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_DESC",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ORDER_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.ORDER_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_SORT_TYPE_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.SORT_TYPE_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_SORT_طبيعي": "mkdocs_awesome_pages_plugin.meta.Meta.SORT_NATURAL",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_TITLE_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.TITLE_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ارانج_REST_TOKEN": "mkdocs_awesome_pages_plugin.meta.Meta.ARRANGE_REST_TOKEN",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_ارانج_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.ARRANGE_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_اطوِ_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.COLLAPSE_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_اطوِ_سينجل_PAGES_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.COLLAPSE_SINGLE_PAGES_ATTRIBUTE",
    "مكدوكس_اويسوم_باجيس_بلوجين_ميتا_ميتا_يجنور_CASE_اتريبوت": "mkdocs_awesome_pages_plugin.meta.Meta.IGNORE_CASE_ATTRIBUTE",
}

IMPORT_MODULES = ['mkdocs_awesome_pages_plugin', 'mkdocs_awesome_pages_plugin.meta', 'mkdocs_awesome_pages_plugin.navigation', 'mkdocs_awesome_pages_plugin.options', 'mkdocs_awesome_pages_plugin.plugin', 'mkdocs_awesome_pages_plugin.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_awesome_pages_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_AWESOME_PAGES_PLUGIN_HELP = [
    "# mkdocs_awesome_pages_plugin - مكتبة mkdocs_awesome_pages_plugin للغة APL",
]

_MKDOCS_AWESOME_PAGES_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_awesome_pages_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_AWESOME_PAGES_PLUGIN_CONSTS:
        return MKDOCS_AWESOME_PAGES_PLUGIN_CONSTS[word]
    if word in MKDOCS_AWESOME_PAGES_PLUGIN_FUNCS:
        return MKDOCS_AWESOME_PAGES_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_AWESOME_PAGES_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_AWESOME_PAGES_PLUGIN_TOKEN.sub(_mkdocs_awesome_pages_plugin_replace, text)
