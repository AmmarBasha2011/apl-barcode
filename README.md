Last updated: 2026-12-02

# مكتبة barcode للغة APL

الباركود. كلمات عربية للغة APL تلف حزمة Python الحقيقية `barcode`.

## التثبيت

```
عمار مكتبة تحميل barcode
```

أو من داخل مشروعك:

```apl
استورد barcode
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `barcode`، فلازم تكون متسطبة:

```
pip install python-barcode
```

## الكلمات اللي بتضيفها

**105 عنصراً عربياً** (الدوال: 82، الثوابت: 23).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باركود_أساس_باركود` | `barcode.base.Barcode` | دالة |
| `باركود_أساس_باركود_إلى_اسي` | `barcode.base.Barcode.to_ascii` | دالة |
| `باركود_أساس_باركود_اكتب` | `barcode.base.Barcode.write` | دالة |
| `باركود_أساس_باركود_بويلد` | `barcode.base.Barcode.build` | دالة |
| `باركود_أساس_باركود_جلب_فولكود` | `barcode.base.Barcode.get_fullcode` | دالة |
| `باركود_أساس_باركود_ريندير` | `barcode.base.Barcode.render` | دالة |
| `باركود_أساس_باركود_ساف` | `barcode.base.Barcode.save` | دالة |
| `باركود_بيباركود_إنشاء_باركود` | `barcode.pybarcode.create_barcode` | دالة |
| `باركود_بيباركود_قائمة_أنواع` | `barcode.pybarcode.list_types` | دالة |
| `باركود_بيباركود_مين` | `barcode.pybarcode.main` | دالة |
| `باركود_جلب` | `barcode.get` | دالة |
| `باركود_جلب_كلاس` | `barcode.get_class` | دالة |
| `باركود_جينيرات` | `barcode.generate` | دالة |
| `باركود_كودابار_كودابار` | `barcode.codabar.CODABAR` | دالة |
| `باركود_كودابار_كودابار_بويلد` | `barcode.codabar.CODABAR.build` | دالة |
| `باركود_كودابار_كودابار_جلب_فولكود` | `barcode.codabar.CODABAR.get_fullcode` | دالة |
| `باركود_كوديكس_PZN7` | `barcode.codex.PZN7` | دالة |
| `باركود_كوديكس_PZN7_جلب_فولكود` | `barcode.codex.PZN7.get_fullcode` | دالة |
| `باركود_كوديكس_PZN7_كالكولات_تشيكسوم` | `barcode.codex.PZN7.calculate_checksum` | دالة |
| `باركود_كوديكس_PZN8` | `barcode.codex.PZN8` | دالة |
| `باركود_كوديكس_تشيك_كود` | `barcode.codex.check_code` | دالة |
| `باركود_كوديكس_جس_1_128` | `barcode.codex.Gs1_128` | دالة |
| `باركود_كوديكس_جس_1_128_جلب_فولكود` | `barcode.codex.Gs1_128.get_fullcode` | دالة |
| `باركود_كوديكس_كود_128` | `barcode.codex.Code128` | دالة |
| `باركود_كوديكس_كود_128_بويلد` | `barcode.codex.Code128.build` | دالة |
| `باركود_كوديكس_كود_128_جلب_فولكود` | `barcode.codex.Code128.get_fullcode` | دالة |
| `باركود_كوديكس_كود_128_ريندير` | `barcode.codex.Code128.render` | دالة |
| `باركود_كوديكس_كود_39` | `barcode.codex.Code39` | دالة |
| `باركود_كوديكس_كود_39_بويلد` | `barcode.codex.Code39.build` | دالة |
| `باركود_كوديكس_كود_39_جلب_فولكود` | `barcode.codex.Code39.get_fullcode` | دالة |
| `باركود_كوديكس_كود_39_ريندير` | `barcode.codex.Code39.render` | دالة |
| `باركود_كوديكس_كود_39_كالكولات_تشيكسوم` | `barcode.codex.Code39.calculate_checksum` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A` | `barcode.upc.UniversalProductCodeA` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A_إلى_اسي` | `barcode.upc.UniversalProductCodeA.to_ascii` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A_بويلد` | `barcode.upc.UniversalProductCodeA.build` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A_جلب_فولكود` | `barcode.upc.UniversalProductCodeA.get_fullcode` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A_ريندير` | `barcode.upc.UniversalProductCodeA.render` | دالة |
| `باركود_وبك_ونيفيرسال_ضرب_كود_A_كالكولات_تشيكسوم` | `barcode.upc.UniversalProductCodeA.calculate_checksum` | دالة |
| `باركود_وريتير_SVG_وريتير` | `barcode.writer.SVGWriter` | دالة |
| `باركود_وريتير_SVG_وريتير_اكتب` | `barcode.writer.SVGWriter.write` | دالة |
| `باركود_وريتير_SVG_وريتير_ساف` | `barcode.writer.SVGWriter.save` | دالة |
| `باركود_وريتير_أساس_وريتير` | `barcode.writer.BaseWriter` | دالة |
| `باركود_وريتير_أساس_وريتير_اكتب` | `barcode.writer.BaseWriter.write` | دالة |
| `باركود_وريتير_أساس_وريتير_باكيد` | `barcode.writer.BaseWriter.packed` | دالة |
| `باركود_وريتير_أساس_وريتير_ريجيستير_رد_نداء` | `barcode.writer.BaseWriter.register_callback` | دالة |
| `باركود_وريتير_أساس_وريتير_ريندير` | `barcode.writer.BaseWriter.render` | دالة |
| `باركود_وريتير_أساس_وريتير_ساف` | `barcode.writer.BaseWriter.save` | دالة |
| `باركود_وريتير_أساس_وريتير_ضبط_خيارات` | `barcode.writer.BaseWriter.set_options` | دالة |
| `باركود_وريتير_أساس_وريتير_كالكولات_حجم` | `barcode.writer.BaseWriter.calculate_size` | دالة |
| `باركود_وريتير_إنشاء_سفج_وبجيكت` | `barcode.writer.create_svg_object` | دالة |
| `باركود_وريتير_بت_2_م` | `barcode.writer.pt2mm` | دالة |
| `باركود_وريتير_م_2_بكس` | `barcode.writer.mm2px` | دالة |
| `باركود_وريتير_يماج_وريتير` | `barcode.writer.ImageWriter` | دالة |
| `باركود_وريتير_يماج_وريتير_اكتب` | `barcode.writer.ImageWriter.write` | دالة |
| `باركود_وريتير_يماج_وريتير_ساف` | `barcode.writer.ImageWriter.save` | دالة |
| `باركود_يتف_ITF` | `barcode.itf.ITF` | دالة |
| `باركود_يتف_ITF_بويلد` | `barcode.itf.ITF.build` | دالة |
| `باركود_يتف_ITF_جلب_فولكود` | `barcode.itf.ITF.get_fullcode` | دالة |
| `باركود_يتف_ITF_ريندير` | `barcode.itf.ITF.render` | دالة |
| `باركود_يرورس_باركود_خطأ` | `barcode.errors.BarcodeError` | دالة |
| `باركود_يرورس_باركود_نوت_فاوند_خطأ` | `barcode.errors.BarcodeNotFoundError` | دالة |
| `باركود_يرورس_رقم_من_ديجيتس_خطأ` | `barcode.errors.NumberOfDigitsError` | دالة |
| `باركود_يرورس_ورونج_كاونتري_كود_خطأ` | `barcode.errors.WrongCountryCodeError` | دالة |
| `باركود_يرورس_يليجال_تشاراكتير_خطأ` | `barcode.errors.IllegalCharacterError` | دالة |
| `باركود_يسكسن_ينتيرناتيونال_ستاندارد_بوك_رقم_10` | `barcode.isxn.InternationalStandardBookNumber10` | دالة |
| `باركود_يسكسن_ينتيرناتيونال_ستاندارد_بوك_رقم_13` | `barcode.isxn.InternationalStandardBookNumber13` | دالة |
| `باركود_يسكسن_ينتيرناتيونال_ستاندارد_سيريال_رقم` | `barcode.isxn.InternationalStandardSerialNumber` | دالة |
| `باركود_يسكسن_ينتيرناتيونال_ستاندارد_سيريال_رقم_ماك_ين` | `barcode.isxn.InternationalStandardSerialNumber.make_ean` | دالة |
| `باركود_ين_جابان_ارتيكل_رقم` | `barcode.ean.JapanArticleNumber` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13` | `barcode.ean.EuropeanArticleNumber13` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_إلى_اسي` | `barcode.ean.EuropeanArticleNumber13.to_ascii` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_بويلد` | `barcode.ean.EuropeanArticleNumber13.build` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_جلب_فولكود` | `barcode.ean.EuropeanArticleNumber13.get_fullcode` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_ريندير` | `barcode.ean.EuropeanArticleNumber13.render` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_كالكولات_تشيكسوم` | `barcode.ean.EuropeanArticleNumber13.calculate_checksum` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_13_ويث_جوارد` | `barcode.ean.EuropeanArticleNumber13WithGuard` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_14` | `barcode.ean.EuropeanArticleNumber14` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_14_كالكولات_تشيكسوم` | `barcode.ean.EuropeanArticleNumber14.calculate_checksum` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_8` | `barcode.ean.EuropeanArticleNumber8` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_8_بويلد` | `barcode.ean.EuropeanArticleNumber8.build` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_8_جلب_فولكود` | `barcode.ean.EuropeanArticleNumber8.get_fullcode` | دالة |
| `باركود_ين_يوروبين_ارتيكل_رقم_8_ويث_جوارد` | `barcode.ean.EuropeanArticleNumber8WithGuard` | دالة |
| `باركود_TYPE_تشيكينج` | `barcode.TYPE_CHECKING` | ثابت |
| `باركود_أساس_TYPE_تشيكينج` | `barcode.base.TYPE_CHECKING` | ثابت |
| `باركود_تشارسيتس_كود_128_STOP` | `barcode.charsets.code128.STOP` | ثابت |
| `باركود_تشارسيتس_كود_39_B` | `barcode.charsets.code39.B` | ثابت |
| `باركود_تشارسيتس_كود_39_E` | `barcode.charsets.code39.E` | ثابت |
| `باركود_تشارسيتس_كود_39_EDGE` | `barcode.charsets.code39.EDGE` | ثابت |
| `باركود_تشارسيتس_كود_39_ميدل` | `barcode.charsets.code39.MIDDLE` | ثابت |
| `باركود_تشارسيتس_وبك_EDGE` | `barcode.charsets.upc.EDGE` | ثابت |
| `باركود_تشارسيتس_وبك_ميدل` | `barcode.charsets.upc.MIDDLE` | ثابت |
| `باركود_تشارسيتس_يتف_START` | `barcode.charsets.itf.START` | ثابت |
| `باركود_تشارسيتس_يتف_STOP` | `barcode.charsets.itf.STOP` | ثابت |
| `باركود_تشارسيتس_ين_EDGE` | `barcode.charsets.ean.EDGE` | ثابت |
| `باركود_تشارسيتس_ين_ميدل` | `barcode.charsets.ean.MIDDLE` | ثابت |
| `باركود_كوديكس_MIN_QUIET_ZONE` | `barcode.codex.MIN_QUIET_ZONE` | ثابت |
| `باركود_كوديكس_MIN_SIZE` | `barcode.codex.MIN_SIZE` | ثابت |
| `باركود_كوديكس_TYPE_تشيكينج` | `barcode.codex.TYPE_CHECKING` | ثابت |
| `باركود_كوديكس_جس_1_128_FNC1_CHAR` | `barcode.codex.Gs1_128.FNC1_CHAR` | ثابت |
| `باركود_وريتير_PATH` | `barcode.writer.PATH` | ثابت |
| `باركود_وريتير_SIZE` | `barcode.writer.SIZE` | ثابت |
| `باركود_وريتير_TYPE_تشيكينج` | `barcode.writer.TYPE_CHECKING` | ثابت |
| `باركود_وريتير_كومينت` | `barcode.writer.COMMENT` | ثابت |
| `باركود_يتف_MIN_QUIET_ZONE` | `barcode.itf.MIN_QUIET_ZONE` | ثابت |
| `باركود_يتف_MIN_SIZE` | `barcode.itf.MIN_SIZE` | ثابت |
