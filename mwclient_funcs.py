"""مولّد تلقائياً — مكتبة mwclient لـ APL.

مكتبة mwclient للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mwclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MWCLIENT_FUNCS = {
    "موكلينت_باج_باج": "mwclient.page.Page",
    "موكلينت_باج_باج_ألحق": "mwclient.page.Page.append",
    "موكلينت_باج_باج_احذف": "mwclient.page.Page.delete",
    "موكلينت_باج_باج_باكلينكس": "mwclient.page.Page.backlinks",
    "موكلينت_باج_باج_بريبيند": "mwclient.page.Page.prepend",
    "موكلينت_باج_باج_بورج": "mwclient.page.Page.purge",
    "موكلينت_باج_باج_تاوتش": "mwclient.page.Page.touch",
    "موكلينت_باج_باج_تيمبلاتيس": "mwclient.page.Page.templates",
    "موكلينت_باج_باج_جلب_توكين": "mwclient.page.Page.get_token",
    "موكلينت_باج_باج_ريديريكتس_إلى": "mwclient.page.Page.redirects_to",
    "موكلينت_باج_باج_ريسولف_ريديريكت": "mwclient.page.Page.resolve_redirect",
    "موكلينت_باج_باج_ريفيسيونس": "mwclient.page.Page.revisions",
    "موكلينت_باج_باج_ساف": "mwclient.page.Page.save",
    "موكلينت_باج_باج_ستريب_ناميسباك": "mwclient.page.Page.strip_namespace",
    "موكلينت_باج_باج_كاتيجوريس": "mwclient.page.Page.categories",
    "موكلينت_باج_باج_كان": "mwclient.page.Page.can",
    "موكلينت_باج_باج_لانجلينكس": "mwclient.page.Page.langlinks",
    "موكلينت_باج_باج_لينكس": "mwclient.page.Page.links",
    "موكلينت_باج_باج_موف": "mwclient.page.Page.move",
    "موكلينت_باج_باج_نص": "mwclient.page.Page.text",
    "موكلينت_باج_باج_نورماليز_تيتل": "mwclient.page.Page.normalize_title",
    "موكلينت_باج_باج_هاندل_يديت_خطأ": "mwclient.page.Page.handle_edit_error",
    "موكلينت_باج_باج_يديت": "mwclient.page.Page.edit",
    "موكلينت_باج_باج_يكستلينكس": "mwclient.page.Page.extlinks",
    "موكلينت_باج_باج_يماجيس": "mwclient.page.Page.images",
    "موكلينت_باج_باج_يمبيديدين": "mwclient.page.Page.embeddedin",
    "موكلينت_باج_باج_يولينكس": "mwclient.page.Page.iwlinks",
    "موكلينت_كلينت_سيت": "mwclient.client.Site",
    "موكلينت_كلينت_سيت_ابي": "mwclient.client.Site.api",
    "موكلينت_كلينت_سيت_اسك": "mwclient.client.Site.ask",
    "موكلينت_كلينت_سيت_الباجيس": "mwclient.client.Site.allpages",
    "موكلينت_كلينت_سيت_الكاتيجوريس": "mwclient.client.Site.allcategories",
    "موكلينت_كلينت_سيت_الوسيرس": "mwclient.client.Site.allusers",
    "موكلينت_كلينت_سيت_اليماجيس": "mwclient.client.Site.allimages",
    "موكلينت_كلينت_سيت_الينكس": "mwclient.client.Site.alllinks",
    "موكلينت_كلينت_سيت_باترول": "mwclient.client.Site.patrol",
    "موكلينت_كلينت_سيت_بارس": "mwclient.client.Site.parse",
    "موكلينت_كلينت_سيت_بلوكس": "mwclient.client.Site.blocks",
    "موكلينت_كلينت_سيت_بوست": "mwclient.client.Site.post",
    "موكلينت_كلينت_سيت_تشيكوسيرلوج": "mwclient.client.Site.checkuserlog",
    "موكلينت_كلينت_سيت_جلب": "mwclient.client.Site.get",
    "موكلينت_كلينت_سيت_جلب_توكين": "mwclient.client.Site.get_token",
    "موكلينت_كلينت_سيت_ديليتيدريفيسيونس": "mwclient.client.Site.deletedrevisions",
    "موكلينت_كلينت_سيت_راو_ابي": "mwclient.client.Site.raw_api",
    "موكلينت_كلينت_سيت_راو_استدعاء": "mwclient.client.Site.raw_call",
    "موكلينت_كلينت_سيت_راو_فهرس": "mwclient.client.Site.raw_index",
    "موكلينت_كلينت_سيت_ريسينتشانجيس": "mwclient.client.Site.recentchanges",
    "موكلينت_كلينت_سيت_ريفيسيونس": "mwclient.client.Site.revisions",
    "موكلينت_كلينت_سيت_ريكوير": "mwclient.client.Site.require",
    "موكلينت_كلينت_سيت_سيت_ينيت": "mwclient.client.Site.site_init",
    "موكلينت_كلينت_سيت_سيرتش": "mwclient.client.Site.search",
    "موكلينت_كلينت_سيت_عشوائي": "mwclient.client.Site.random",
    "موكلينت_كلينت_سيت_فيرسيون_صف_فروم_جينيراتور": "mwclient.client.Site.version_tuple_from_generator",
    "موكلينت_كلينت_سيت_كلينتلوجين": "mwclient.client.Site.clientlogin",
    "موكلينت_كلينت_سيت_لوجيفينتس": "mwclient.client.Site.logevents",
    "موكلينت_كلينت_سيت_لوجين": "mwclient.client.Site.login",
    "موكلينت_كلينت_سيت_مقطع_وبلود": "mwclient.client.Site.chunk_upload",
    "موكلينت_كلينت_سيت_هاندل_ابي_نتيجة": "mwclient.client.Site.handle_api_result",
    "موكلينت_كلينت_سيت_واتشليست": "mwclient.client.Site.watchlist",
    "موكلينت_كلينت_سيت_وبلود": "mwclient.client.Site.upload",
    "موكلينت_كلينت_سيت_وسيرس": "mwclient.client.Site.users",
    "موكلينت_كلينت_سيت_وسيركونتريبوتيونس": "mwclient.client.Site.usercontributions",
    "موكلينت_كلينت_سيت_يكسباندتيمبلاتيس": "mwclient.client.Site.expandtemplates",
    "موكلينت_كلينت_سيت_يكستورلوساج": "mwclient.client.Site.exturlusage",
    "موكلينت_كلينت_سيت_يميل": "mwclient.client.Site.email",
    "موكلينت_ليستينج_باج_بروبيرتي": "mwclient.listing.PageProperty",
    "موكلينت_ليستينج_باج_بروبيرتي_جينيراتور": "mwclient.listing.PagePropertyGenerator",
    "موكلينت_ليستينج_باج_بروبيرتي_ضبط_تكرار": "mwclient.listing.PageProperty.set_iter",
    "موكلينت_ليستينج_باج_قائمة": "mwclient.listing.PageList",
    "موكلينت_ليستينج_باج_قائمة_جلب": "mwclient.listing.PageList.get",
    "موكلينت_ليستينج_باج_قائمة_جويس_ناميسباك": "mwclient.listing.PageList.guess_namespace",
    "موكلينت_ليستينج_جينيراتور_قائمة": "mwclient.listing.GeneratorList",
    "موكلينت_ليستينج_جينيراتور_قائمة_حمّل_مقطع": "mwclient.listing.GeneratorList.load_chunk",
    "موكلينت_ليستينج_ريفيسيونس_مكرر": "mwclient.listing.RevisionsIterator",
    "موكلينت_ليستينج_ريفيسيونس_مكرر_حمّل_مقطع": "mwclient.listing.RevisionsIterator.load_chunk",
    "موكلينت_ليستينج_قائمة": "mwclient.listing.List",
    "موكلينت_ليستينج_قائمة_جلب_بريفيكس": "mwclient.listing.List.get_prefix",
    "موكلينت_ليستينج_قائمة_جلب_قائمة": "mwclient.listing.List.get_list",
    "موكلينت_ليستينج_قائمة_جينيرات_كوارجس": "mwclient.listing.List.generate_kwargs",
    "موكلينت_ليستينج_قائمة_حمّل_مقطع": "mwclient.listing.List.load_chunk",
    "موكلينت_ليستينج_قائمة_ضبط_تكرار": "mwclient.listing.List.set_iter",
    "موكلينت_ليستينج_كاتيجوري": "mwclient.listing.Category",
    "موكلينت_ليستينج_كاتيجوري_ميمبيرس": "mwclient.listing.Category.members",
    "موكلينت_ليستينج_نيستيد_قائمة": "mwclient.listing.NestedList",
    "موكلينت_ليستينج_نيستيد_قائمة_ضبط_تكرار": "mwclient.listing.NestedList.set_iter",
    "موكلينت_نوم_سليبير": "mwclient.sleep.Sleeper",
    "موكلينت_نوم_سليبير_نوم": "mwclient.sleep.Sleeper.sleep",
    "موكلينت_نوم_سليبيرس": "mwclient.sleep.Sleepers",
    "موكلينت_نوم_سليبيرس_ماك": "mwclient.sleep.Sleepers.make",
    "موكلينت_وتيل_اقرأ_ين_تشونكس": "mwclient.util.read_in_chunks",
    "موكلينت_وتيل_بارس_تيميستامب": "mwclient.util.parse_timestamp",
    "موكلينت_وتيل_هاندل_حد": "mwclient.util.handle_limit",
    "موكلينت_يرورس_API_خطأ": "mwclient.errors.APIError",
    "موكلينت_يرورس_API_ديسابليد_خطأ": "mwclient.errors.APIDisabledError",
    "موكلينت_يرورس_O_اوث_اوثوريزاتيون_خطأ": "mwclient.errors.OAuthAuthorizationError",
    "موكلينت_يرورس_اسيرت_وسير_فيليد_خطأ": "mwclient.errors.AssertUserFailedError",
    "موكلينت_يرورس_بروتيكتيد_باج_خطأ": "mwclient.errors.ProtectedPageError",
    "موكلينت_يرورس_لوجين_خطأ": "mwclient.errors.LoginError",
    "موكلينت_يرورس_ماكسيموم_ريتريس_يكسيديد": "mwclient.errors.MaximumRetriesExceeded",
    "موكلينت_يرورس_ملف_يكسيستس": "mwclient.errors.FileExists",
    "موكلينت_يرورس_مو_كلينت_خطأ": "mwclient.errors.MwClientError",
    "موكلينت_يرورس_ميديا_ويكي_فيرسيون_خطأ": "mwclient.errors.MediaWikiVersionError",
    "موكلينت_يرورس_نو_اكتب_ابي": "mwclient.errors.NoWriteApi",
    "موكلينت_يرورس_نو_سبيسيفيد_يميل": "mwclient.errors.NoSpecifiedEmail",
    "موكلينت_يرورس_وسير_بلوكيد": "mwclient.errors.UserBlocked",
    "موكلينت_يرورس_يديت_خطأ": "mwclient.errors.EditError",
    "موكلينت_يرورس_يميل_خطأ": "mwclient.errors.EmailError",
    "موكلينت_يرورس_ينسوفيسينت_بيرميسيون": "mwclient.errors.InsufficientPermission",
    "موكلينت_يرورس_ينفاليد_باج_تيتل": "mwclient.errors.InvalidPageTitle",
    "موكلينت_يرورس_ينفاليد_ريسبونس": "mwclient.errors.InvalidResponse",
    "موكلينت_يماج_يماج": "mwclient.image.Image",
    "موكلينت_يماج_يماج_دوبليكاتيفيليس": "mwclient.image.Image.duplicatefiles",
    "موكلينت_يماج_يماج_دونلود": "mwclient.image.Image.download",
    "موكلينت_يماج_يماج_يماجيهيستوري": "mwclient.image.Image.imagehistory",
    "موكلينت_يماج_يماج_يماجيوساج": "mwclient.image.Image.imageusage",
}

MWCLIENT_CONSTS = {
    "موكلينت_كلينت_USER_AGENT": "mwclient.client.USER_AGENT",
}

IMPORT_MODULES = ['mwclient', 'mwclient.client', 'mwclient.errors', 'mwclient.image', 'mwclient.listing', 'mwclient.page', 'mwclient.sleep', 'mwclient.util']
IMPORT_CHECK = r"(?<![\w.])(?:mwclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MWCLIENT_HELP = [
    "# mwclient - مكتبة mwclient للغة APL",
]

_MWCLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mwclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MWCLIENT_CONSTS:
        return MWCLIENT_CONSTS[word]
    if word in MWCLIENT_FUNCS:
        return MWCLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MWCLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MWCLIENT_TOKEN.sub(_mwclient_replace, text)
