"""مولّد تلقائياً — مكتبة validx لـ APL.

مكتبة validx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية validx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALIDX_FUNCS = {
    "فاليدكس_بلاتفورم_جلب_أدنى_تيميستامب": "validx.platform.get_min_timestamp",
    "فاليدكس_بلاتفورم_جلب_أقصى_تيميستامب": "validx.platform.get_max_timestamp",
    "فاليدكس_بي_أرقام_ديسيمال": "validx.py.numbers.Decimal",
    "فاليدكس_بي_أرقام_صحيح": "validx.py.numbers.Int",
    "فاليدكس_بي_أرقام_عشري": "validx.py.numbers.Float",
    "فاليدكس_بي_بولس_منطقي": "validx.py.bools.Bool",
    "فاليدكس_بي_بيبيلينيس_كل_من": "validx.py.pipelines.AllOf",
    "فاليدكس_بي_بيبيلينيس_واحد_من": "validx.py.pipelines.OneOf",
    "فاليدكس_بي_تشارس_بايتات": "validx.py.chars.Bytes",
    "فاليدكس_بي_تشارس_نص": "validx.py.chars.Str",
    "فاليدكس_بي_داتيتيميس_تاريخ": "validx.py.datetimes.Date",
    "فاليدكس_بي_داتيتيميس_تاريخ_ووقت": "validx.py.datetimes.Datetime",
    "فاليدكس_بي_داتيتيميس_وقت": "validx.py.datetimes.Time",
    "فاليدكس_بي_سبيسيال_أي": "validx.py.special.Any",
    "فاليدكس_بي_سبيسيال_كسول_ريف": "validx.py.special.LazyRef",
    "فاليدكس_بي_سبيسيال_كونست": "validx.py.special.Const",
    "فاليدكس_بي_سبيسيال_كونست_بارامس": "validx.py.special.Const.params",
    "فاليدكس_بي_سبيسيال_نوع": "validx.py.special.Type",
    "فاليدكس_بي_كلاسيس_أضف": "validx.py.classes.add",
    "فاليدكس_بي_كلاسيس_جلب": "validx.py.classes.get",
    "فاليدكس_بي_كونتينيرس_صف": "validx.py.containers.Tuple",
    "فاليدكس_بي_كونتينيرس_ضبط": "validx.py.containers.Set",
    "فاليدكس_بي_كونتينيرس_قائمة": "validx.py.containers.List",
    "فاليدكس_بي_كونتينيرس_قاموس": "validx.py.containers.Dict",
    "فاليدكس_بي_مجرد_فاليداتور": "validx.py.abstract.Validator",
    "فاليدكس_بي_مجرد_فاليداتور_بارامس": "validx.py.abstract.Validator.params",
    "فاليدكس_بي_مجرد_فاليداتور_حمّل": "validx.py.abstract.Validator.load",
    "فاليدكس_بي_مجرد_فاليداتور_فرّغ": "validx.py.abstract.Validator.dump",
    "فاليدكس_بي_مجرد_فاليداتور_كلون": "validx.py.abstract.Validator.clone",
    "فاليدكس_بي_ينستانسيس_أضف": "validx.py.instances.add",
    "فاليدكس_بي_ينستانسيس_امسح": "validx.py.instances.clear",
    "فاليدكس_بي_ينستانسيس_بوت": "validx.py.instances.put",
    "فاليدكس_بي_ينستانسيس_جلب": "validx.py.instances.get",
    "فاليدكس_سي_أرقام_ديسيمال": "validx.cy.numbers.Decimal",
    "فاليدكس_سي_أرقام_صحيح": "validx.cy.numbers.Int",
    "فاليدكس_سي_أرقام_عشري": "validx.cy.numbers.Float",
    "فاليدكس_سي_بولس_منطقي": "validx.cy.bools.Bool",
    "فاليدكس_سي_بيبيلينيس_كل_من": "validx.cy.pipelines.AllOf",
    "فاليدكس_سي_بيبيلينيس_واحد_من": "validx.cy.pipelines.OneOf",
    "فاليدكس_سي_تشارس_بايتات": "validx.cy.chars.Bytes",
    "فاليدكس_سي_تشارس_نص": "validx.cy.chars.Str",
    "فاليدكس_سي_داتيتيميس_تاريخ": "validx.cy.datetimes.Date",
    "فاليدكس_سي_داتيتيميس_تاريخ_ووقت": "validx.cy.datetimes.Datetime",
    "فاليدكس_سي_داتيتيميس_وقت": "validx.cy.datetimes.Time",
    "فاليدكس_سي_سبيسيال_أي": "validx.cy.special.Any",
    "فاليدكس_سي_سبيسيال_كسول_ريف": "validx.cy.special.LazyRef",
    "فاليدكس_سي_سبيسيال_كونست": "validx.cy.special.Const",
    "فاليدكس_سي_سبيسيال_كونست_بارامس": "validx.cy.special.Const.params",
    "فاليدكس_سي_سبيسيال_نوع": "validx.cy.special.Type",
    "فاليدكس_سي_كونتينيرس_صف": "validx.cy.containers.Tuple",
    "فاليدكس_سي_كونتينيرس_ضبط": "validx.cy.containers.Set",
    "فاليدكس_سي_كونتينيرس_قائمة": "validx.cy.containers.List",
    "فاليدكس_سي_كونتينيرس_قاموس": "validx.cy.containers.Dict",
    "فاليدكس_سي_مجرد_فاليداتور": "validx.cy.abstract.Validator",
    "فاليدكس_سي_مجرد_فاليداتور_بارامس": "validx.cy.abstract.Validator.params",
    "فاليدكس_سي_مجرد_فاليداتور_حمّل": "validx.cy.abstract.Validator.load",
    "فاليدكس_سي_مجرد_فاليداتور_فرّغ": "validx.cy.abstract.Validator.dump",
    "فاليدكس_سي_مجرد_فاليداتور_كلون": "validx.cy.abstract.Validator.clone",
    "فاليدكس_كونتراكتس_يكسبيكت": "validx.contracts.expect",
    "فاليدكس_كونتراكتس_يكسبيكت_تسلسل": "validx.contracts.expect_sequence",
    "فاليدكس_كونتراكتس_يكسبيكت_صف": "validx.contracts.expect_tuple",
    "فاليدكس_كونتراكتس_يكسبيكت_طول": "validx.contracts.expect_length",
    "فاليدكس_كونتراكتس_يكسبيكت_علم": "validx.contracts.expect_flag",
    "فاليدكس_كونتراكتس_يكسبيكت_كالابل": "validx.contracts.expect_callable",
    "فاليدكس_كونتراكتس_يكسبيكت_كونتينير": "validx.contracts.expect_container",
    "فاليدكس_كونتراكتس_يكسبيكت_مابينج": "validx.contracts.expect_mapping",
    "فاليدكس_كونتراكتس_يكسبيكت_نص": "validx.contracts.expect_str",
    "فاليدكس_يكسك_فورماتير_فورماتير": "validx.exc.formatter.Formatter",
    "فاليدكس_يكسك_ماركيرس_ستيب": "validx.exc.markers.Step",
    "فاليدكس_يكسك_ماركيرس_يكسترا": "validx.exc.markers.Extra",
    "فاليدكس_يكسك_يرورس_أدنى_طول_خطأ": "validx.exc.errors.MinLengthError",
    "فاليدكس_يكسك_يرورس_أدنى_قيمة_خطأ": "validx.exc.errors.MinValueError",
    "فاليدكس_يكسك_يرورس_أقصى_طول_خطأ": "validx.exc.errors.MaxLengthError",
    "فاليدكس_يكسك_يرورس_أقصى_قيمة_خطأ": "validx.exc.errors.MaxValueError",
    "فاليدكس_يكسك_يرورس_باتيرن_طابق_خطأ": "validx.exc.errors.PatternMatchError",
    "فاليدكس_يكسك_يرورس_تاريخ_ووقت_بارس_خطأ": "validx.exc.errors.DatetimeParseError",
    "فاليدكس_يكسك_يرورس_تاريخ_ووقت_نوع_خطأ": "validx.exc.errors.DatetimeTypeError",
    "فاليدكس_يكسك_يرورس_خيارات_خطأ": "validx.exc.errors.OptionsError",
    "فاليدكس_يكسك_يرورس_رقم_خطأ": "validx.exc.errors.NumberError",
    "فاليدكس_يكسك_يرورس_ريكورسيون_أقصى_ديبث_خطأ": "validx.exc.errors.RecursionMaxDepthError",
    "فاليدكس_يكسك_يرورس_ستشيما_خطأ": "validx.exc.errors.SchemaError",
    "فاليدكس_يكسك_يرورس_ستشيما_خطأ_أضف_كونتيكست": "validx.exc.errors.SchemaError.add_context",
    "فاليدكس_يكسك_يرورس_ستشيما_خطأ_رتّب": "validx.exc.errors.SchemaError.sort",
    "فاليدكس_يكسك_يرورس_شرط_خطأ": "validx.exc.errors.ConditionError",
    "فاليدكس_يكسك_يرورس_صف_طول_خطأ": "validx.exc.errors.TupleLengthError",
    "فاليدكس_يكسك_يرورس_فاليداتيون_خطأ": "validx.exc.errors.ValidationError",
    "فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_أضف_كونتيكست": "validx.exc.errors.ValidationError.add_context",
    "فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_رتّب": "validx.exc.errors.ValidationError.sort",
    "فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_فورمات_خطأ": "validx.exc.errors.ValidationError.format_error",
    "فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_فورمات_كونتيكست": "validx.exc.errors.ValidationError.format_context",
    "فاليدكس_يكسك_يرورس_فوربيدين_مفتاح_خطأ": "validx.exc.errors.ForbiddenKeyError",
    "فاليدكس_يكسك_يرورس_كويرك_خطأ": "validx.exc.errors.CoerceError",
    "فاليدكس_يكسك_يرورس_مابينج_مفتاح_خطأ": "validx.exc.errors.MappingKeyError",
    "فاليدكس_يكسك_يرورس_ميسينج_مفتاح_خطأ": "validx.exc.errors.MissingKeyError",
    "فاليدكس_يكسك_يرورس_نص_ديكود_خطأ": "validx.exc.errors.StrDecodeError",
    "فاليدكس_يكسك_يرورس_ينفاليد_نوع_خطأ": "validx.exc.errors.InvalidTypeError",
}

VALIDX_CONSTS = {
    "فاليدكس_بلاتفورم_MAX_تيميستامب": "validx.platform.MAX_TIMESTAMP",
    "فاليدكس_بلاتفورم_MIN_تيميستامب": "validx.platform.MIN_TIMESTAMP",
}

IMPORT_MODULES = ['validx', 'validx.contracts', 'validx.cy.abstract', 'validx.cy.bools', 'validx.cy.chars', 'validx.cy.containers', 'validx.cy.datetimes', 'validx.cy.numbers', 'validx.cy.pipelines', 'validx.cy.special', 'validx.exc.errors', 'validx.exc.formatter', 'validx.exc.markers', 'validx.platform', 'validx.py.abstract', 'validx.py.bools', 'validx.py.chars', 'validx.py.classes', 'validx.py.containers', 'validx.py.datetimes', 'validx.py.instances', 'validx.py.numbers', 'validx.py.pipelines', 'validx.py.special']
IMPORT_CHECK = r"(?<![\w.])(?:validx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALIDX_HELP = [
    "# validx - مكتبة validx للغة APL",
]

_VALIDX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _validx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALIDX_CONSTS:
        return VALIDX_CONSTS[word]
    if word in VALIDX_FUNCS:
        return VALIDX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALIDX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALIDX_TOKEN.sub(_validx_replace, text)
