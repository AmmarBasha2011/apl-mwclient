# مكتبة mwclient للغة APL

مكتبة mwclient للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mwclient`.

## التثبيت

```
عمار مكتبة تحميل mwclient
```

أو من داخل مشروعك:

```apl
استورد mwclient
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mwclient`، فلازم تكون متسطبة:

```
pip install mwclient
```

## الكلمات اللي بتضيفها

**116 عنصراً عربياً** (الدوال: 115، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكلينت_باج_باج` | `mwclient.page.Page` | دالة |
| `موكلينت_باج_باج_ألحق` | `mwclient.page.Page.append` | دالة |
| `موكلينت_باج_باج_احذف` | `mwclient.page.Page.delete` | دالة |
| `موكلينت_باج_باج_باكلينكس` | `mwclient.page.Page.backlinks` | دالة |
| `موكلينت_باج_باج_بريبيند` | `mwclient.page.Page.prepend` | دالة |
| `موكلينت_باج_باج_بورج` | `mwclient.page.Page.purge` | دالة |
| `موكلينت_باج_باج_تاوتش` | `mwclient.page.Page.touch` | دالة |
| `موكلينت_باج_باج_تيمبلاتيس` | `mwclient.page.Page.templates` | دالة |
| `موكلينت_باج_باج_جلب_توكين` | `mwclient.page.Page.get_token` | دالة |
| `موكلينت_باج_باج_ريديريكتس_إلى` | `mwclient.page.Page.redirects_to` | دالة |
| `موكلينت_باج_باج_ريسولف_ريديريكت` | `mwclient.page.Page.resolve_redirect` | دالة |
| `موكلينت_باج_باج_ريفيسيونس` | `mwclient.page.Page.revisions` | دالة |
| `موكلينت_باج_باج_ساف` | `mwclient.page.Page.save` | دالة |
| `موكلينت_باج_باج_ستريب_ناميسباك` | `mwclient.page.Page.strip_namespace` | دالة |
| `موكلينت_باج_باج_كاتيجوريس` | `mwclient.page.Page.categories` | دالة |
| `موكلينت_باج_باج_كان` | `mwclient.page.Page.can` | دالة |
| `موكلينت_باج_باج_لانجلينكس` | `mwclient.page.Page.langlinks` | دالة |
| `موكلينت_باج_باج_لينكس` | `mwclient.page.Page.links` | دالة |
| `موكلينت_باج_باج_موف` | `mwclient.page.Page.move` | دالة |
| `موكلينت_باج_باج_نص` | `mwclient.page.Page.text` | دالة |
| `موكلينت_باج_باج_نورماليز_تيتل` | `mwclient.page.Page.normalize_title` | دالة |
| `موكلينت_باج_باج_هاندل_يديت_خطأ` | `mwclient.page.Page.handle_edit_error` | دالة |
| `موكلينت_باج_باج_يديت` | `mwclient.page.Page.edit` | دالة |
| `موكلينت_باج_باج_يكستلينكس` | `mwclient.page.Page.extlinks` | دالة |
| `موكلينت_باج_باج_يماجيس` | `mwclient.page.Page.images` | دالة |
| `موكلينت_باج_باج_يمبيديدين` | `mwclient.page.Page.embeddedin` | دالة |
| `موكلينت_باج_باج_يولينكس` | `mwclient.page.Page.iwlinks` | دالة |
| `موكلينت_كلينت_سيت` | `mwclient.client.Site` | دالة |
| `موكلينت_كلينت_سيت_ابي` | `mwclient.client.Site.api` | دالة |
| `موكلينت_كلينت_سيت_اسك` | `mwclient.client.Site.ask` | دالة |
| `موكلينت_كلينت_سيت_الباجيس` | `mwclient.client.Site.allpages` | دالة |
| `موكلينت_كلينت_سيت_الكاتيجوريس` | `mwclient.client.Site.allcategories` | دالة |
| `موكلينت_كلينت_سيت_الوسيرس` | `mwclient.client.Site.allusers` | دالة |
| `موكلينت_كلينت_سيت_اليماجيس` | `mwclient.client.Site.allimages` | دالة |
| `موكلينت_كلينت_سيت_الينكس` | `mwclient.client.Site.alllinks` | دالة |
| `موكلينت_كلينت_سيت_باترول` | `mwclient.client.Site.patrol` | دالة |
| `موكلينت_كلينت_سيت_بارس` | `mwclient.client.Site.parse` | دالة |
| `موكلينت_كلينت_سيت_بلوكس` | `mwclient.client.Site.blocks` | دالة |
| `موكلينت_كلينت_سيت_بوست` | `mwclient.client.Site.post` | دالة |
| `موكلينت_كلينت_سيت_تشيكوسيرلوج` | `mwclient.client.Site.checkuserlog` | دالة |
| `موكلينت_كلينت_سيت_جلب` | `mwclient.client.Site.get` | دالة |
| `موكلينت_كلينت_سيت_جلب_توكين` | `mwclient.client.Site.get_token` | دالة |
| `موكلينت_كلينت_سيت_ديليتيدريفيسيونس` | `mwclient.client.Site.deletedrevisions` | دالة |
| `موكلينت_كلينت_سيت_راو_ابي` | `mwclient.client.Site.raw_api` | دالة |
| `موكلينت_كلينت_سيت_راو_استدعاء` | `mwclient.client.Site.raw_call` | دالة |
| `موكلينت_كلينت_سيت_راو_فهرس` | `mwclient.client.Site.raw_index` | دالة |
| `موكلينت_كلينت_سيت_ريسينتشانجيس` | `mwclient.client.Site.recentchanges` | دالة |
| `موكلينت_كلينت_سيت_ريفيسيونس` | `mwclient.client.Site.revisions` | دالة |
| `موكلينت_كلينت_سيت_ريكوير` | `mwclient.client.Site.require` | دالة |
| `موكلينت_كلينت_سيت_سيت_ينيت` | `mwclient.client.Site.site_init` | دالة |
| `موكلينت_كلينت_سيت_سيرتش` | `mwclient.client.Site.search` | دالة |
| `موكلينت_كلينت_سيت_عشوائي` | `mwclient.client.Site.random` | دالة |
| `موكلينت_كلينت_سيت_فيرسيون_صف_فروم_جينيراتور` | `mwclient.client.Site.version_tuple_from_generator` | دالة |
| `موكلينت_كلينت_سيت_كلينتلوجين` | `mwclient.client.Site.clientlogin` | دالة |
| `موكلينت_كلينت_سيت_لوجيفينتس` | `mwclient.client.Site.logevents` | دالة |
| `موكلينت_كلينت_سيت_لوجين` | `mwclient.client.Site.login` | دالة |
| `موكلينت_كلينت_سيت_مقطع_وبلود` | `mwclient.client.Site.chunk_upload` | دالة |
| `موكلينت_كلينت_سيت_هاندل_ابي_نتيجة` | `mwclient.client.Site.handle_api_result` | دالة |
| `موكلينت_كلينت_سيت_واتشليست` | `mwclient.client.Site.watchlist` | دالة |
| `موكلينت_كلينت_سيت_وبلود` | `mwclient.client.Site.upload` | دالة |
| `موكلينت_كلينت_سيت_وسيرس` | `mwclient.client.Site.users` | دالة |
| `موكلينت_كلينت_سيت_وسيركونتريبوتيونس` | `mwclient.client.Site.usercontributions` | دالة |
| `موكلينت_كلينت_سيت_يكسباندتيمبلاتيس` | `mwclient.client.Site.expandtemplates` | دالة |
| `موكلينت_كلينت_سيت_يكستورلوساج` | `mwclient.client.Site.exturlusage` | دالة |
| `موكلينت_كلينت_سيت_يميل` | `mwclient.client.Site.email` | دالة |
| `موكلينت_ليستينج_باج_بروبيرتي` | `mwclient.listing.PageProperty` | دالة |
| `موكلينت_ليستينج_باج_بروبيرتي_جينيراتور` | `mwclient.listing.PagePropertyGenerator` | دالة |
| `موكلينت_ليستينج_باج_بروبيرتي_ضبط_تكرار` | `mwclient.listing.PageProperty.set_iter` | دالة |
| `موكلينت_ليستينج_باج_قائمة` | `mwclient.listing.PageList` | دالة |
| `موكلينت_ليستينج_باج_قائمة_جلب` | `mwclient.listing.PageList.get` | دالة |
| `موكلينت_ليستينج_باج_قائمة_جويس_ناميسباك` | `mwclient.listing.PageList.guess_namespace` | دالة |
| `موكلينت_ليستينج_جينيراتور_قائمة` | `mwclient.listing.GeneratorList` | دالة |
| `موكلينت_ليستينج_جينيراتور_قائمة_حمّل_مقطع` | `mwclient.listing.GeneratorList.load_chunk` | دالة |
| `موكلينت_ليستينج_ريفيسيونس_مكرر` | `mwclient.listing.RevisionsIterator` | دالة |
| `موكلينت_ليستينج_ريفيسيونس_مكرر_حمّل_مقطع` | `mwclient.listing.RevisionsIterator.load_chunk` | دالة |
| `موكلينت_ليستينج_قائمة` | `mwclient.listing.List` | دالة |
| `موكلينت_ليستينج_قائمة_جلب_بريفيكس` | `mwclient.listing.List.get_prefix` | دالة |
| `موكلينت_ليستينج_قائمة_جلب_قائمة` | `mwclient.listing.List.get_list` | دالة |
| `موكلينت_ليستينج_قائمة_جينيرات_كوارجس` | `mwclient.listing.List.generate_kwargs` | دالة |
| `موكلينت_ليستينج_قائمة_حمّل_مقطع` | `mwclient.listing.List.load_chunk` | دالة |
| `موكلينت_ليستينج_قائمة_ضبط_تكرار` | `mwclient.listing.List.set_iter` | دالة |
| `موكلينت_ليستينج_كاتيجوري` | `mwclient.listing.Category` | دالة |
| `موكلينت_ليستينج_كاتيجوري_ميمبيرس` | `mwclient.listing.Category.members` | دالة |
| `موكلينت_ليستينج_نيستيد_قائمة` | `mwclient.listing.NestedList` | دالة |
| `موكلينت_ليستينج_نيستيد_قائمة_ضبط_تكرار` | `mwclient.listing.NestedList.set_iter` | دالة |
| `موكلينت_نوم_سليبير` | `mwclient.sleep.Sleeper` | دالة |
| `موكلينت_نوم_سليبير_نوم` | `mwclient.sleep.Sleeper.sleep` | دالة |
| `موكلينت_نوم_سليبيرس` | `mwclient.sleep.Sleepers` | دالة |
| `موكلينت_نوم_سليبيرس_ماك` | `mwclient.sleep.Sleepers.make` | دالة |
| `موكلينت_وتيل_اقرأ_ين_تشونكس` | `mwclient.util.read_in_chunks` | دالة |
| `موكلينت_وتيل_بارس_تيميستامب` | `mwclient.util.parse_timestamp` | دالة |
| `موكلينت_وتيل_هاندل_حد` | `mwclient.util.handle_limit` | دالة |
| `موكلينت_يرورس_API_خطأ` | `mwclient.errors.APIError` | دالة |
| `موكلينت_يرورس_API_ديسابليد_خطأ` | `mwclient.errors.APIDisabledError` | دالة |
| `موكلينت_يرورس_O_اوث_اوثوريزاتيون_خطأ` | `mwclient.errors.OAuthAuthorizationError` | دالة |
| `موكلينت_يرورس_اسيرت_وسير_فيليد_خطأ` | `mwclient.errors.AssertUserFailedError` | دالة |
| `موكلينت_يرورس_بروتيكتيد_باج_خطأ` | `mwclient.errors.ProtectedPageError` | دالة |
| `موكلينت_يرورس_لوجين_خطأ` | `mwclient.errors.LoginError` | دالة |
| `موكلينت_يرورس_ماكسيموم_ريتريس_يكسيديد` | `mwclient.errors.MaximumRetriesExceeded` | دالة |
| `موكلينت_يرورس_ملف_يكسيستس` | `mwclient.errors.FileExists` | دالة |
| `موكلينت_يرورس_مو_كلينت_خطأ` | `mwclient.errors.MwClientError` | دالة |
| `موكلينت_يرورس_ميديا_ويكي_فيرسيون_خطأ` | `mwclient.errors.MediaWikiVersionError` | دالة |
| `موكلينت_يرورس_نو_اكتب_ابي` | `mwclient.errors.NoWriteApi` | دالة |
| `موكلينت_يرورس_نو_سبيسيفيد_يميل` | `mwclient.errors.NoSpecifiedEmail` | دالة |
| `موكلينت_يرورس_وسير_بلوكيد` | `mwclient.errors.UserBlocked` | دالة |
| `موكلينت_يرورس_يديت_خطأ` | `mwclient.errors.EditError` | دالة |
| `موكلينت_يرورس_يميل_خطأ` | `mwclient.errors.EmailError` | دالة |
| `موكلينت_يرورس_ينسوفيسينت_بيرميسيون` | `mwclient.errors.InsufficientPermission` | دالة |
| `موكلينت_يرورس_ينفاليد_باج_تيتل` | `mwclient.errors.InvalidPageTitle` | دالة |
| `موكلينت_يرورس_ينفاليد_ريسبونس` | `mwclient.errors.InvalidResponse` | دالة |
| `موكلينت_يماج_يماج` | `mwclient.image.Image` | دالة |
| `موكلينت_يماج_يماج_دوبليكاتيفيليس` | `mwclient.image.Image.duplicatefiles` | دالة |
| `موكلينت_يماج_يماج_دونلود` | `mwclient.image.Image.download` | دالة |
| `موكلينت_يماج_يماج_يماجيهيستوري` | `mwclient.image.Image.imagehistory` | دالة |
| `موكلينت_يماج_يماج_يماجيوساج` | `mwclient.image.Image.imageusage` | دالة |
| `موكلينت_كلينت_USER_AGENT` | `mwclient.client.USER_AGENT` | ثابت |
