# مكتبة codacy للغة APL

مكتبة codacy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `codacy`.

## التثبيت

```
عمار مكتبة تحميل codacy
```

أو من داخل مشروعك:

```apl
استورد codacy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `codacy`، فلازم تكون متسطبة:

```
pip install codacy-coverage
```

## الكلمات اللي بتضيفها

**13 عنصراً عربياً** (الدوال: 8، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوداسي_ريبورتير_بارس_ريبورت_ملف` | `codacy.reporter.parse_report_file` | دالة |
| `كوداسي_ريبورتير_جلب_جيت_ديريكتوري` | `codacy.reporter.get_git_directory` | دالة |
| `كوداسي_ريبورتير_جلب_جيت_ريفيسيون_هاش` | `codacy.reporter.get_git_revision_hash` | دالة |
| `كوداسي_ريبورتير_جينيرات_فيلينام` | `codacy.reporter.generate_filename` | دالة |
| `كوداسي_ريبورتير_شغّل` | `codacy.reporter.run` | دالة |
| `كوداسي_ريبورتير_ميرج_اند_راوند_ريبورتس` | `codacy.reporter.merge_and_round_reports` | دالة |
| `كوداسي_ريبورتير_وبلود_ريبورت` | `codacy.reporter.upload_report` | دالة |
| `كوداسي_مين` | `codacy.main` | دالة |
| `كوداسي_ريبورتير_BAD_ريكويست` | `codacy.reporter.BAD_REQUEST` | ثابت |
| `كوداسي_ريبورتير_MAX_ريتريس` | `codacy.reporter.MAX_RETRIES` | ثابت |
| `كوداسي_ريبورتير_URL` | `codacy.reporter.URL` | ثابت |
| `كوداسي_ريبورتير_افتراضي_ريبورت_FILE` | `codacy.reporter.DEFAULT_REPORT_FILE` | ثابت |
| `كوداسي_ريبورتير_كوداسي_BASE_API_URL` | `codacy.reporter.CODACY_BASE_API_URL` | ثابت |
