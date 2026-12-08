# مكتبة tablediff_cli للغة APL

مكتبة tablediff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tablediff`.

## التثبيت

```
عمار مكتبة تحميل tablediff_cli
```

أو من داخل مشروعك:

```apl
استورد tablediff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tablediff`، فلازم تكون متسطبة:

```
pip install tablediff-cli
```

## الكلمات اللي بتضيفها

**16 عنصراً عربياً** (الدوال: 16، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تابليديف_رينديريرس_ريندير_ستشيما_ديف` | `tablediff.renderers.render_schema_diff` | دالة |
| `تابليديف_رينديريرس_ريندير_سوماري` | `tablediff.renderers.render_summary` | دالة |
| `تابليديف_رينديريرس_ريندير_سوماري_تابل` | `tablediff.renderers.render_summary_table` | دالة |
| `تابليديف_رينديريرس_ريندير_يد_سامبليس` | `tablediff.renderers.render_id_samples` | دالة |
| `تابليديف_رينديريرس_ريندير_يكستينديد_تابل` | `tablediff.renderers.render_extended_table` | دالة |
| `تابليديف_كلي_بويلد_بارسير` | `tablediff.cli.build_parser` | دالة |
| `تابليديف_كلي_مين` | `tablediff.cli.main` | دالة |
| `تابليديف_موديلس_تابل_ميتا` | `tablediff.models.TableMeta` | دالة |
| `تابليديف_موديلس_ديف_نتيجة` | `tablediff.models.DiffResult` | دالة |
| `تابليديف_موديلس_ستشيما_ديف_نتيجة` | `tablediff.models.SchemaDiffResult` | دالة |
| `تابليديف_ينجين_تابل_ديف` | `tablediff.engine.table_diff` | دالة |
| `تابليديف_ينجين_جلب_ستشيما` | `tablediff.engine.get_schema` | دالة |
| `تابليديف_ينجين_حمّل_كسف_إلى_دوكدب` | `tablediff.engine.load_csv_to_duckdb` | دالة |
| `تابليديف_ينجين_ستشيما_ديف` | `tablediff.engine.schema_diff` | دالة |
| `تابليديف_ينجين_كالكولات_ديفيرينسيس` | `tablediff.engine.calculate_differences` | دالة |
| `تابليديف_ينجين_كويري_تابل` | `tablediff.engine.query_table` | دالة |
