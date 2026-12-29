Last updated: 2026-12-15

# مكتبة validx للغة APL

مكتبة validx للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `validx`.

## التثبيت

```
عمار مكتبة تحميل validx
```

أو من داخل مشروعك:

```apl
استورد validx
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `validx`، فلازم تكون متسطبة:

```
pip install validx
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 96، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاليدكس_بلاتفورم_جلب_أدنى_تيميستامب` | `validx.platform.get_min_timestamp` | دالة |
| `فاليدكس_بلاتفورم_جلب_أقصى_تيميستامب` | `validx.platform.get_max_timestamp` | دالة |
| `فاليدكس_بي_أرقام_ديسيمال` | `validx.py.numbers.Decimal` | دالة |
| `فاليدكس_بي_أرقام_صحيح` | `validx.py.numbers.Int` | دالة |
| `فاليدكس_بي_أرقام_عشري` | `validx.py.numbers.Float` | دالة |
| `فاليدكس_بي_بولس_منطقي` | `validx.py.bools.Bool` | دالة |
| `فاليدكس_بي_بيبيلينيس_كل_من` | `validx.py.pipelines.AllOf` | دالة |
| `فاليدكس_بي_بيبيلينيس_واحد_من` | `validx.py.pipelines.OneOf` | دالة |
| `فاليدكس_بي_تشارس_بايتات` | `validx.py.chars.Bytes` | دالة |
| `فاليدكس_بي_تشارس_نص` | `validx.py.chars.Str` | دالة |
| `فاليدكس_بي_داتيتيميس_تاريخ` | `validx.py.datetimes.Date` | دالة |
| `فاليدكس_بي_داتيتيميس_تاريخ_ووقت` | `validx.py.datetimes.Datetime` | دالة |
| `فاليدكس_بي_داتيتيميس_وقت` | `validx.py.datetimes.Time` | دالة |
| `فاليدكس_بي_سبيسيال_أي` | `validx.py.special.Any` | دالة |
| `فاليدكس_بي_سبيسيال_كسول_ريف` | `validx.py.special.LazyRef` | دالة |
| `فاليدكس_بي_سبيسيال_كونست` | `validx.py.special.Const` | دالة |
| `فاليدكس_بي_سبيسيال_كونست_بارامس` | `validx.py.special.Const.params` | دالة |
| `فاليدكس_بي_سبيسيال_نوع` | `validx.py.special.Type` | دالة |
| `فاليدكس_بي_كلاسيس_أضف` | `validx.py.classes.add` | دالة |
| `فاليدكس_بي_كلاسيس_جلب` | `validx.py.classes.get` | دالة |
| `فاليدكس_بي_كونتينيرس_صف` | `validx.py.containers.Tuple` | دالة |
| `فاليدكس_بي_كونتينيرس_ضبط` | `validx.py.containers.Set` | دالة |
| `فاليدكس_بي_كونتينيرس_قائمة` | `validx.py.containers.List` | دالة |
| `فاليدكس_بي_كونتينيرس_قاموس` | `validx.py.containers.Dict` | دالة |
| `فاليدكس_بي_مجرد_فاليداتور` | `validx.py.abstract.Validator` | دالة |
| `فاليدكس_بي_مجرد_فاليداتور_بارامس` | `validx.py.abstract.Validator.params` | دالة |
| `فاليدكس_بي_مجرد_فاليداتور_حمّل` | `validx.py.abstract.Validator.load` | دالة |
| `فاليدكس_بي_مجرد_فاليداتور_فرّغ` | `validx.py.abstract.Validator.dump` | دالة |
| `فاليدكس_بي_مجرد_فاليداتور_كلون` | `validx.py.abstract.Validator.clone` | دالة |
| `فاليدكس_بي_ينستانسيس_أضف` | `validx.py.instances.add` | دالة |
| `فاليدكس_بي_ينستانسيس_امسح` | `validx.py.instances.clear` | دالة |
| `فاليدكس_بي_ينستانسيس_بوت` | `validx.py.instances.put` | دالة |
| `فاليدكس_بي_ينستانسيس_جلب` | `validx.py.instances.get` | دالة |
| `فاليدكس_سي_أرقام_ديسيمال` | `validx.cy.numbers.Decimal` | دالة |
| `فاليدكس_سي_أرقام_صحيح` | `validx.cy.numbers.Int` | دالة |
| `فاليدكس_سي_أرقام_عشري` | `validx.cy.numbers.Float` | دالة |
| `فاليدكس_سي_بولس_منطقي` | `validx.cy.bools.Bool` | دالة |
| `فاليدكس_سي_بيبيلينيس_كل_من` | `validx.cy.pipelines.AllOf` | دالة |
| `فاليدكس_سي_بيبيلينيس_واحد_من` | `validx.cy.pipelines.OneOf` | دالة |
| `فاليدكس_سي_تشارس_بايتات` | `validx.cy.chars.Bytes` | دالة |
| `فاليدكس_سي_تشارس_نص` | `validx.cy.chars.Str` | دالة |
| `فاليدكس_سي_داتيتيميس_تاريخ` | `validx.cy.datetimes.Date` | دالة |
| `فاليدكس_سي_داتيتيميس_تاريخ_ووقت` | `validx.cy.datetimes.Datetime` | دالة |
| `فاليدكس_سي_داتيتيميس_وقت` | `validx.cy.datetimes.Time` | دالة |
| `فاليدكس_سي_سبيسيال_أي` | `validx.cy.special.Any` | دالة |
| `فاليدكس_سي_سبيسيال_كسول_ريف` | `validx.cy.special.LazyRef` | دالة |
| `فاليدكس_سي_سبيسيال_كونست` | `validx.cy.special.Const` | دالة |
| `فاليدكس_سي_سبيسيال_كونست_بارامس` | `validx.cy.special.Const.params` | دالة |
| `فاليدكس_سي_سبيسيال_نوع` | `validx.cy.special.Type` | دالة |
| `فاليدكس_سي_كونتينيرس_صف` | `validx.cy.containers.Tuple` | دالة |
| `فاليدكس_سي_كونتينيرس_ضبط` | `validx.cy.containers.Set` | دالة |
| `فاليدكس_سي_كونتينيرس_قائمة` | `validx.cy.containers.List` | دالة |
| `فاليدكس_سي_كونتينيرس_قاموس` | `validx.cy.containers.Dict` | دالة |
| `فاليدكس_سي_مجرد_فاليداتور` | `validx.cy.abstract.Validator` | دالة |
| `فاليدكس_سي_مجرد_فاليداتور_بارامس` | `validx.cy.abstract.Validator.params` | دالة |
| `فاليدكس_سي_مجرد_فاليداتور_حمّل` | `validx.cy.abstract.Validator.load` | دالة |
| `فاليدكس_سي_مجرد_فاليداتور_فرّغ` | `validx.cy.abstract.Validator.dump` | دالة |
| `فاليدكس_سي_مجرد_فاليداتور_كلون` | `validx.cy.abstract.Validator.clone` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت` | `validx.contracts.expect` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_تسلسل` | `validx.contracts.expect_sequence` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_صف` | `validx.contracts.expect_tuple` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_طول` | `validx.contracts.expect_length` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_علم` | `validx.contracts.expect_flag` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_كالابل` | `validx.contracts.expect_callable` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_كونتينير` | `validx.contracts.expect_container` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_مابينج` | `validx.contracts.expect_mapping` | دالة |
| `فاليدكس_كونتراكتس_يكسبيكت_نص` | `validx.contracts.expect_str` | دالة |
| `فاليدكس_يكسك_فورماتير_فورماتير` | `validx.exc.formatter.Formatter` | دالة |
| `فاليدكس_يكسك_ماركيرس_ستيب` | `validx.exc.markers.Step` | دالة |
| `فاليدكس_يكسك_ماركيرس_يكسترا` | `validx.exc.markers.Extra` | دالة |
| `فاليدكس_يكسك_يرورس_أدنى_طول_خطأ` | `validx.exc.errors.MinLengthError` | دالة |
| `فاليدكس_يكسك_يرورس_أدنى_قيمة_خطأ` | `validx.exc.errors.MinValueError` | دالة |
| `فاليدكس_يكسك_يرورس_أقصى_طول_خطأ` | `validx.exc.errors.MaxLengthError` | دالة |
| `فاليدكس_يكسك_يرورس_أقصى_قيمة_خطأ` | `validx.exc.errors.MaxValueError` | دالة |
| `فاليدكس_يكسك_يرورس_باتيرن_طابق_خطأ` | `validx.exc.errors.PatternMatchError` | دالة |
| `فاليدكس_يكسك_يرورس_تاريخ_ووقت_بارس_خطأ` | `validx.exc.errors.DatetimeParseError` | دالة |
| `فاليدكس_يكسك_يرورس_تاريخ_ووقت_نوع_خطأ` | `validx.exc.errors.DatetimeTypeError` | دالة |
| `فاليدكس_يكسك_يرورس_خيارات_خطأ` | `validx.exc.errors.OptionsError` | دالة |
| `فاليدكس_يكسك_يرورس_رقم_خطأ` | `validx.exc.errors.NumberError` | دالة |
| `فاليدكس_يكسك_يرورس_ريكورسيون_أقصى_ديبث_خطأ` | `validx.exc.errors.RecursionMaxDepthError` | دالة |
| `فاليدكس_يكسك_يرورس_ستشيما_خطأ` | `validx.exc.errors.SchemaError` | دالة |
| `فاليدكس_يكسك_يرورس_ستشيما_خطأ_أضف_كونتيكست` | `validx.exc.errors.SchemaError.add_context` | دالة |
| `فاليدكس_يكسك_يرورس_ستشيما_خطأ_رتّب` | `validx.exc.errors.SchemaError.sort` | دالة |
| `فاليدكس_يكسك_يرورس_شرط_خطأ` | `validx.exc.errors.ConditionError` | دالة |
| `فاليدكس_يكسك_يرورس_صف_طول_خطأ` | `validx.exc.errors.TupleLengthError` | دالة |
| `فاليدكس_يكسك_يرورس_فاليداتيون_خطأ` | `validx.exc.errors.ValidationError` | دالة |
| `فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_أضف_كونتيكست` | `validx.exc.errors.ValidationError.add_context` | دالة |
| `فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_رتّب` | `validx.exc.errors.ValidationError.sort` | دالة |
| `فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_فورمات_خطأ` | `validx.exc.errors.ValidationError.format_error` | دالة |
| `فاليدكس_يكسك_يرورس_فاليداتيون_خطأ_فورمات_كونتيكست` | `validx.exc.errors.ValidationError.format_context` | دالة |
| `فاليدكس_يكسك_يرورس_فوربيدين_مفتاح_خطأ` | `validx.exc.errors.ForbiddenKeyError` | دالة |
| `فاليدكس_يكسك_يرورس_كويرك_خطأ` | `validx.exc.errors.CoerceError` | دالة |
| `فاليدكس_يكسك_يرورس_مابينج_مفتاح_خطأ` | `validx.exc.errors.MappingKeyError` | دالة |
| `فاليدكس_يكسك_يرورس_ميسينج_مفتاح_خطأ` | `validx.exc.errors.MissingKeyError` | دالة |
| `فاليدكس_يكسك_يرورس_نص_ديكود_خطأ` | `validx.exc.errors.StrDecodeError` | دالة |
| `فاليدكس_يكسك_يرورس_ينفاليد_نوع_خطأ` | `validx.exc.errors.InvalidTypeError` | دالة |
| `فاليدكس_بلاتفورم_MAX_تيميستامب` | `validx.platform.MAX_TIMESTAMP` | ثابت |
| `فاليدكس_بلاتفورم_MIN_تيميستامب` | `validx.platform.MIN_TIMESTAMP` | ثابت |
