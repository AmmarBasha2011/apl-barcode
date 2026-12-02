"""مولّد تلقائياً — مكتبة barcode لـ APL.

الباركود.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية barcode، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BARCODE_FUNCS = {
    "باركود_أساس_باركود": "barcode.base.Barcode",
    "باركود_أساس_باركود_إلى_اسي": "barcode.base.Barcode.to_ascii",
    "باركود_أساس_باركود_اكتب": "barcode.base.Barcode.write",
    "باركود_أساس_باركود_بويلد": "barcode.base.Barcode.build",
    "باركود_أساس_باركود_جلب_فولكود": "barcode.base.Barcode.get_fullcode",
    "باركود_أساس_باركود_ريندير": "barcode.base.Barcode.render",
    "باركود_أساس_باركود_ساف": "barcode.base.Barcode.save",
    "باركود_بيباركود_إنشاء_باركود": "barcode.pybarcode.create_barcode",
    "باركود_بيباركود_قائمة_أنواع": "barcode.pybarcode.list_types",
    "باركود_بيباركود_مين": "barcode.pybarcode.main",
    "باركود_جلب": "barcode.get",
    "باركود_جلب_كلاس": "barcode.get_class",
    "باركود_جينيرات": "barcode.generate",
    "باركود_كودابار_كودابار": "barcode.codabar.CODABAR",
    "باركود_كودابار_كودابار_بويلد": "barcode.codabar.CODABAR.build",
    "باركود_كودابار_كودابار_جلب_فولكود": "barcode.codabar.CODABAR.get_fullcode",
    "باركود_كوديكس_PZN7": "barcode.codex.PZN7",
    "باركود_كوديكس_PZN7_جلب_فولكود": "barcode.codex.PZN7.get_fullcode",
    "باركود_كوديكس_PZN7_كالكولات_تشيكسوم": "barcode.codex.PZN7.calculate_checksum",
    "باركود_كوديكس_PZN8": "barcode.codex.PZN8",
    "باركود_كوديكس_تشيك_كود": "barcode.codex.check_code",
    "باركود_كوديكس_جس_1_128": "barcode.codex.Gs1_128",
    "باركود_كوديكس_جس_1_128_جلب_فولكود": "barcode.codex.Gs1_128.get_fullcode",
    "باركود_كوديكس_كود_128": "barcode.codex.Code128",
    "باركود_كوديكس_كود_128_بويلد": "barcode.codex.Code128.build",
    "باركود_كوديكس_كود_128_جلب_فولكود": "barcode.codex.Code128.get_fullcode",
    "باركود_كوديكس_كود_128_ريندير": "barcode.codex.Code128.render",
    "باركود_كوديكس_كود_39": "barcode.codex.Code39",
    "باركود_كوديكس_كود_39_بويلد": "barcode.codex.Code39.build",
    "باركود_كوديكس_كود_39_جلب_فولكود": "barcode.codex.Code39.get_fullcode",
    "باركود_كوديكس_كود_39_ريندير": "barcode.codex.Code39.render",
    "باركود_كوديكس_كود_39_كالكولات_تشيكسوم": "barcode.codex.Code39.calculate_checksum",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A": "barcode.upc.UniversalProductCodeA",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A_إلى_اسي": "barcode.upc.UniversalProductCodeA.to_ascii",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A_بويلد": "barcode.upc.UniversalProductCodeA.build",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A_جلب_فولكود": "barcode.upc.UniversalProductCodeA.get_fullcode",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A_ريندير": "barcode.upc.UniversalProductCodeA.render",
    "باركود_وبك_ونيفيرسال_ضرب_كود_A_كالكولات_تشيكسوم": "barcode.upc.UniversalProductCodeA.calculate_checksum",
    "باركود_وريتير_SVG_وريتير": "barcode.writer.SVGWriter",
    "باركود_وريتير_SVG_وريتير_اكتب": "barcode.writer.SVGWriter.write",
    "باركود_وريتير_SVG_وريتير_ساف": "barcode.writer.SVGWriter.save",
    "باركود_وريتير_أساس_وريتير": "barcode.writer.BaseWriter",
    "باركود_وريتير_أساس_وريتير_اكتب": "barcode.writer.BaseWriter.write",
    "باركود_وريتير_أساس_وريتير_باكيد": "barcode.writer.BaseWriter.packed",
    "باركود_وريتير_أساس_وريتير_ريجيستير_رد_نداء": "barcode.writer.BaseWriter.register_callback",
    "باركود_وريتير_أساس_وريتير_ريندير": "barcode.writer.BaseWriter.render",
    "باركود_وريتير_أساس_وريتير_ساف": "barcode.writer.BaseWriter.save",
    "باركود_وريتير_أساس_وريتير_ضبط_خيارات": "barcode.writer.BaseWriter.set_options",
    "باركود_وريتير_أساس_وريتير_كالكولات_حجم": "barcode.writer.BaseWriter.calculate_size",
    "باركود_وريتير_إنشاء_سفج_وبجيكت": "barcode.writer.create_svg_object",
    "باركود_وريتير_بت_2_م": "barcode.writer.pt2mm",
    "باركود_وريتير_م_2_بكس": "barcode.writer.mm2px",
    "باركود_وريتير_يماج_وريتير": "barcode.writer.ImageWriter",
    "باركود_وريتير_يماج_وريتير_اكتب": "barcode.writer.ImageWriter.write",
    "باركود_وريتير_يماج_وريتير_ساف": "barcode.writer.ImageWriter.save",
    "باركود_يتف_ITF": "barcode.itf.ITF",
    "باركود_يتف_ITF_بويلد": "barcode.itf.ITF.build",
    "باركود_يتف_ITF_جلب_فولكود": "barcode.itf.ITF.get_fullcode",
    "باركود_يتف_ITF_ريندير": "barcode.itf.ITF.render",
    "باركود_يرورس_باركود_خطأ": "barcode.errors.BarcodeError",
    "باركود_يرورس_باركود_نوت_فاوند_خطأ": "barcode.errors.BarcodeNotFoundError",
    "باركود_يرورس_رقم_من_ديجيتس_خطأ": "barcode.errors.NumberOfDigitsError",
    "باركود_يرورس_ورونج_كاونتري_كود_خطأ": "barcode.errors.WrongCountryCodeError",
    "باركود_يرورس_يليجال_تشاراكتير_خطأ": "barcode.errors.IllegalCharacterError",
    "باركود_يسكسن_ينتيرناتيونال_ستاندارد_بوك_رقم_10": "barcode.isxn.InternationalStandardBookNumber10",
    "باركود_يسكسن_ينتيرناتيونال_ستاندارد_بوك_رقم_13": "barcode.isxn.InternationalStandardBookNumber13",
    "باركود_يسكسن_ينتيرناتيونال_ستاندارد_سيريال_رقم": "barcode.isxn.InternationalStandardSerialNumber",
    "باركود_يسكسن_ينتيرناتيونال_ستاندارد_سيريال_رقم_ماك_ين": "barcode.isxn.InternationalStandardSerialNumber.make_ean",
    "باركود_ين_جابان_ارتيكل_رقم": "barcode.ean.JapanArticleNumber",
    "باركود_ين_يوروبين_ارتيكل_رقم_13": "barcode.ean.EuropeanArticleNumber13",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_إلى_اسي": "barcode.ean.EuropeanArticleNumber13.to_ascii",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_بويلد": "barcode.ean.EuropeanArticleNumber13.build",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_جلب_فولكود": "barcode.ean.EuropeanArticleNumber13.get_fullcode",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_ريندير": "barcode.ean.EuropeanArticleNumber13.render",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_كالكولات_تشيكسوم": "barcode.ean.EuropeanArticleNumber13.calculate_checksum",
    "باركود_ين_يوروبين_ارتيكل_رقم_13_ويث_جوارد": "barcode.ean.EuropeanArticleNumber13WithGuard",
    "باركود_ين_يوروبين_ارتيكل_رقم_14": "barcode.ean.EuropeanArticleNumber14",
    "باركود_ين_يوروبين_ارتيكل_رقم_14_كالكولات_تشيكسوم": "barcode.ean.EuropeanArticleNumber14.calculate_checksum",
    "باركود_ين_يوروبين_ارتيكل_رقم_8": "barcode.ean.EuropeanArticleNumber8",
    "باركود_ين_يوروبين_ارتيكل_رقم_8_بويلد": "barcode.ean.EuropeanArticleNumber8.build",
    "باركود_ين_يوروبين_ارتيكل_رقم_8_جلب_فولكود": "barcode.ean.EuropeanArticleNumber8.get_fullcode",
    "باركود_ين_يوروبين_ارتيكل_رقم_8_ويث_جوارد": "barcode.ean.EuropeanArticleNumber8WithGuard",
}

BARCODE_CONSTS = {
    "باركود_TYPE_تشيكينج": "barcode.TYPE_CHECKING",
    "باركود_أساس_TYPE_تشيكينج": "barcode.base.TYPE_CHECKING",
    "باركود_تشارسيتس_كود_128_STOP": "barcode.charsets.code128.STOP",
    "باركود_تشارسيتس_كود_39_B": "barcode.charsets.code39.B",
    "باركود_تشارسيتس_كود_39_E": "barcode.charsets.code39.E",
    "باركود_تشارسيتس_كود_39_EDGE": "barcode.charsets.code39.EDGE",
    "باركود_تشارسيتس_كود_39_ميدل": "barcode.charsets.code39.MIDDLE",
    "باركود_تشارسيتس_وبك_EDGE": "barcode.charsets.upc.EDGE",
    "باركود_تشارسيتس_وبك_ميدل": "barcode.charsets.upc.MIDDLE",
    "باركود_تشارسيتس_يتف_START": "barcode.charsets.itf.START",
    "باركود_تشارسيتس_يتف_STOP": "barcode.charsets.itf.STOP",
    "باركود_تشارسيتس_ين_EDGE": "barcode.charsets.ean.EDGE",
    "باركود_تشارسيتس_ين_ميدل": "barcode.charsets.ean.MIDDLE",
    "باركود_كوديكس_MIN_QUIET_ZONE": "barcode.codex.MIN_QUIET_ZONE",
    "باركود_كوديكس_MIN_SIZE": "barcode.codex.MIN_SIZE",
    "باركود_كوديكس_TYPE_تشيكينج": "barcode.codex.TYPE_CHECKING",
    "باركود_كوديكس_جس_1_128_FNC1_CHAR": "barcode.codex.Gs1_128.FNC1_CHAR",
    "باركود_وريتير_PATH": "barcode.writer.PATH",
    "باركود_وريتير_SIZE": "barcode.writer.SIZE",
    "باركود_وريتير_TYPE_تشيكينج": "barcode.writer.TYPE_CHECKING",
    "باركود_وريتير_كومينت": "barcode.writer.COMMENT",
    "باركود_يتف_MIN_QUIET_ZONE": "barcode.itf.MIN_QUIET_ZONE",
    "باركود_يتف_MIN_SIZE": "barcode.itf.MIN_SIZE",
}

IMPORT_MODULES = ['barcode', 'barcode.base', 'barcode.charsets.code128', 'barcode.charsets.code39', 'barcode.charsets.ean', 'barcode.charsets.itf', 'barcode.charsets.upc', 'barcode.codabar', 'barcode.codex', 'barcode.ean', 'barcode.errors', 'barcode.isxn', 'barcode.itf', 'barcode.pybarcode', 'barcode.upc', 'barcode.version', 'barcode.writer']
IMPORT_CHECK = r"(?<![\w.])(?:barcode)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BARCODE_HELP = [
    "# barcode - الباركود",
]

_BARCODE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _barcode_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BARCODE_CONSTS:
        return BARCODE_CONSTS[word]
    if word in BARCODE_FUNCS:
        return BARCODE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BARCODE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BARCODE_TOKEN.sub(_barcode_replace, text)
