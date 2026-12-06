"""مولّد تلقائياً — مكتبة rasterstats لـ APL.

مكتبة rasterstats للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rasterstats، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RASTERSTATS_FUNCS = {
    "راستيرستاتس_بوينت_بوينت_كويري": "rasterstats.point.point_query",
    "راستيرستاتس_بوينت_بوينت_نافذة_ونيتكسي": "rasterstats.point.point_window_unitxy",
    "راستيرستاتس_بوينت_بيلينير": "rasterstats.point.bilinear",
    "راستيرستاتس_بوينت_جين_بوينت_كويري": "rasterstats.point.gen_point_query",
    "راستيرستاتس_بوينت_جيوم_كسيس": "rasterstats.point.geom_xys",
    "راستيرستاتس_مين_جين_زونال_إحصاءات": "rasterstats.main.gen_zonal_stats",
    "راستيرستاتس_مين_راستير_إحصاءات": "rasterstats.main.raster_stats",
    "راستيرستاتس_مين_زونال_إحصاءات": "rasterstats.main.zonal_stats",
    "راستيرستاتس_وتيلس_إحصاءات_إلى_كسف": "rasterstats.utils.stats_to_csv",
    "راستيرستاتس_وتيلس_بوكسيفي_بوينتس": "rasterstats.utils.boxify_points",
    "راستيرستاتس_وتيلس_تشيك_إحصاءات": "rasterstats.utils.check_stats",
    "راستيرستاتس_وتيلس_جلب_بيرسينتيل": "rasterstats.utils.get_percentile",
    "راستيرستاتس_وتيلس_راستيريز_جيوم": "rasterstats.utils.rasterize_geom",
    "راستيرستاتس_وتيلس_ريماب_كاتيجوريس": "rasterstats.utils.remap_categories",
    "راستيرستاتس_وتيلس_مفتاح_اسوك_فال": "rasterstats.utils.key_assoc_val",
    "راستيرستاتس_يو_اقرأ_فيتوريس": "rasterstats.io.read_features",
    "راستيرستاتس_يو_اقرأ_فيتوريكوليكتيون": "rasterstats.io.read_featurecollection",
    "راستيرستاتس_يو_بارس_فيتور": "rasterstats.io.parse_feature",
    "راستيرستاتس_يو_باوندس_نافذة": "rasterstats.io.bounds_window",
    "راستيرستاتس_يو_باوندليس_اري": "rasterstats.io.boundless_array",
    "راستيرستاتس_يو_بيوند_يكستينت": "rasterstats.io.beyond_extent",
    "راستيرستاتس_يو_راستير": "rasterstats.io.Raster",
    "راستيرستاتس_يو_راستير_اقرأ": "rasterstats.io.Raster.read",
    "راستيرستاتس_يو_راستير_فهرس": "rasterstats.io.Raster.index",
    "راستيرستاتس_يو_روكول": "rasterstats.io.rowcol",
    "راستيرستاتس_يو_فيتور_جينيراتور": "rasterstats.io.feature_generator",
    "راستيرستاتس_يو_نافذة_باوندس": "rasterstats.io.window_bounds",
    "راستيرستاتس_يو_نوداتا_وارنينج": "rasterstats.io.NodataWarning",
    "راستيرستاتس_يو_وراب_جيوم": "rasterstats.io.wrap_geom",
}

RASTERSTATS_CONSTS = {
    "راستيرستاتس_بوينت_افتراضي_CHUNK_SIZE": "rasterstats.point.DEFAULT_CHUNK_SIZE",
    "راستيرستاتس_مين_افتراضي_CHUNK_SIZE": "rasterstats.main.DEFAULT_CHUNK_SIZE",
    "راستيرستاتس_يو_افتراضي_CHUNK_SIZE": "rasterstats.io.DEFAULT_CHUNK_SIZE",
    "راستيرستاتس_يو_افتراضي_ينجين": "rasterstats.io.DEFAULT_ENGINE",
}

IMPORT_MODULES = ['rasterstats', 'rasterstats.io', 'rasterstats.main', 'rasterstats.point', 'rasterstats.utils']
IMPORT_CHECK = r"(?<![\w.])(?:rasterstats)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RASTERSTATS_HELP = [
    "# rasterstats - مكتبة rasterstats للغة APL",
]

_RASTERSTATS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rasterstats_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RASTERSTATS_CONSTS:
        return RASTERSTATS_CONSTS[word]
    if word in RASTERSTATS_FUNCS:
        return RASTERSTATS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RASTERSTATS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RASTERSTATS_TOKEN.sub(_rasterstats_replace, text)
