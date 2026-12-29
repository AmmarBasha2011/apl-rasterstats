Last updated: 2026-12-06

# مكتبة rasterstats للغة APL

مكتبة rasterstats للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rasterstats`.

## التثبيت

```
عمار مكتبة تحميل rasterstats
```

أو من داخل مشروعك:

```apl
استورد rasterstats
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rasterstats`، فلازم تكون متسطبة:

```
pip install rasterstats
```

## الكلمات اللي بتضيفها

**33 عنصراً عربياً** (الدوال: 29، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `راستيرستاتس_بوينت_بوينت_كويري` | `rasterstats.point.point_query` | دالة |
| `راستيرستاتس_بوينت_بوينت_نافذة_ونيتكسي` | `rasterstats.point.point_window_unitxy` | دالة |
| `راستيرستاتس_بوينت_بيلينير` | `rasterstats.point.bilinear` | دالة |
| `راستيرستاتس_بوينت_جين_بوينت_كويري` | `rasterstats.point.gen_point_query` | دالة |
| `راستيرستاتس_بوينت_جيوم_كسيس` | `rasterstats.point.geom_xys` | دالة |
| `راستيرستاتس_مين_جين_زونال_إحصاءات` | `rasterstats.main.gen_zonal_stats` | دالة |
| `راستيرستاتس_مين_راستير_إحصاءات` | `rasterstats.main.raster_stats` | دالة |
| `راستيرستاتس_مين_زونال_إحصاءات` | `rasterstats.main.zonal_stats` | دالة |
| `راستيرستاتس_وتيلس_إحصاءات_إلى_كسف` | `rasterstats.utils.stats_to_csv` | دالة |
| `راستيرستاتس_وتيلس_بوكسيفي_بوينتس` | `rasterstats.utils.boxify_points` | دالة |
| `راستيرستاتس_وتيلس_تشيك_إحصاءات` | `rasterstats.utils.check_stats` | دالة |
| `راستيرستاتس_وتيلس_جلب_بيرسينتيل` | `rasterstats.utils.get_percentile` | دالة |
| `راستيرستاتس_وتيلس_راستيريز_جيوم` | `rasterstats.utils.rasterize_geom` | دالة |
| `راستيرستاتس_وتيلس_ريماب_كاتيجوريس` | `rasterstats.utils.remap_categories` | دالة |
| `راستيرستاتس_وتيلس_مفتاح_اسوك_فال` | `rasterstats.utils.key_assoc_val` | دالة |
| `راستيرستاتس_يو_اقرأ_فيتوريس` | `rasterstats.io.read_features` | دالة |
| `راستيرستاتس_يو_اقرأ_فيتوريكوليكتيون` | `rasterstats.io.read_featurecollection` | دالة |
| `راستيرستاتس_يو_بارس_فيتور` | `rasterstats.io.parse_feature` | دالة |
| `راستيرستاتس_يو_باوندس_نافذة` | `rasterstats.io.bounds_window` | دالة |
| `راستيرستاتس_يو_باوندليس_اري` | `rasterstats.io.boundless_array` | دالة |
| `راستيرستاتس_يو_بيوند_يكستينت` | `rasterstats.io.beyond_extent` | دالة |
| `راستيرستاتس_يو_راستير` | `rasterstats.io.Raster` | دالة |
| `راستيرستاتس_يو_راستير_اقرأ` | `rasterstats.io.Raster.read` | دالة |
| `راستيرستاتس_يو_راستير_فهرس` | `rasterstats.io.Raster.index` | دالة |
| `راستيرستاتس_يو_روكول` | `rasterstats.io.rowcol` | دالة |
| `راستيرستاتس_يو_فيتور_جينيراتور` | `rasterstats.io.feature_generator` | دالة |
| `راستيرستاتس_يو_نافذة_باوندس` | `rasterstats.io.window_bounds` | دالة |
| `راستيرستاتس_يو_نوداتا_وارنينج` | `rasterstats.io.NodataWarning` | دالة |
| `راستيرستاتس_يو_وراب_جيوم` | `rasterstats.io.wrap_geom` | دالة |
| `راستيرستاتس_بوينت_افتراضي_CHUNK_SIZE` | `rasterstats.point.DEFAULT_CHUNK_SIZE` | ثابت |
| `راستيرستاتس_مين_افتراضي_CHUNK_SIZE` | `rasterstats.main.DEFAULT_CHUNK_SIZE` | ثابت |
| `راستيرستاتس_يو_افتراضي_CHUNK_SIZE` | `rasterstats.io.DEFAULT_CHUNK_SIZE` | ثابت |
| `راستيرستاتس_يو_افتراضي_ينجين` | `rasterstats.io.DEFAULT_ENGINE` | ثابت |
