Last updated: 2026-12-07

# مكتبة serpyco للغة APL

مكتبة serpyco للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `serpyco`.

## التثبيت

```
عمار مكتبة تحميل serpyco
```

أو من داخل مشروعك:

```apl
استورد serpyco
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `serpyco`، فلازم تكون متسطبة:

```
pip install serpyco
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 89، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيربيكو_استثناء_أساس_سيربيكو_خطأ` | `serpyco.exception.BaseSerpycoError` | دالة |
| `سيربيكو_استثناء_ستشيما_خطأ` | `serpyco.exception.SchemaError` | دالة |
| `سيربيكو_استثناء_فاليداتيون_خطأ` | `serpyco.exception.ValidationError` | دالة |
| `سيربيكو_استثناء_نو_ينكودير_خطأ` | `serpyco.exception.NoEncoderError` | دالة |
| `سيربيكو_استثناء_نوت_A_بيانات_كلاس_خطأ` | `serpyco.exception.NotADataClassError` | دالة |
| `سيربيكو_ستشيما_افتراضي_جلب_ديفينيتيون_اسم` | `serpyco.schema.default_get_definition_name` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير` | `serpyco.schema.SchemaBuilder` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير_جسون_ستشيما` | `serpyco.schema.SchemaBuilder.json_schema` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير_ريجيستير_جلوبال_نوع` | `serpyco.schema.SchemaBuilder.register_global_type` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير_فيلد_فاليداتورس` | `serpyco.schema.SchemaBuilder.field_validators` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير_نيستيد_بويلديرس` | `serpyco.schema.SchemaBuilder.nested_builders` | دالة |
| `سيربيكو_ستشيما_ستشيما_بويلدير_ونريجيستير_جلوبال_نوع` | `serpyco.schema.SchemaBuilder.unregister_global_type` | دالة |
| `سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير` | `serpyco.serializer.UnionFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.UnionFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_حمّل` | `serpyco.serializer.UnionFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_فرّغ` | `serpyco.serializer.UnionFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير` | `serpyco.serializer.DataClassFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.DataClassFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_حمّل` | `serpyco.serializer.DataClassFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_فرّغ` | `serpyco.serializer.DataClassFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير` | `serpyco.serializer.DataClassIterableFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.DataClassIterableFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_حمّل` | `serpyco.serializer.DataClassIterableFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_فرّغ` | `serpyco.serializer.DataClassIterableFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير` | `serpyco.serializer.DateTimeFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.DateTimeFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_حمّل` | `serpyco.serializer.DateTimeFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_فرّغ` | `serpyco.serializer.DateTimeFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير` | `serpyco.serializer.FixedTupleFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.FixedTupleFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_حمّل` | `serpyco.serializer.FixedTupleFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_فرّغ` | `serpyco.serializer.FixedTupleFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير` | `serpyco.serializer.Serializer` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_جسون_ستشيما` | `serpyco.serializer.Serializer.json_schema` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_جلب_قاموس_مسار` | `serpyco.serializer.Serializer.get_dict_path` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_جلب_وبجيكت_مسار` | `serpyco.serializer.Serializer.get_object_path` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_حمّل` | `serpyco.serializer.Serializer.load` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_حمّل_جسون` | `serpyco.serializer.Serializer.load_json` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_داتاكلاس` | `serpyco.serializer.Serializer.dataclass` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_ريجيستير_جلوبال_نوع` | `serpyco.serializer.Serializer.register_global_type` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_فرّغ` | `serpyco.serializer.Serializer.dump` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_فرّغ_جسون` | `serpyco.serializer.Serializer.dump_json` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_فيلد` | `serpyco.serializer.SerializerField` | دالة |
| `سيربيكو_سيرياليزير_سيرياليزير_ونريجيستير_جلوبال_نوع` | `serpyco.serializer.Serializer.unregister_global_type` | دالة |
| `سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير` | `serpyco.serializer.DictFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.DictFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_حمّل` | `serpyco.serializer.DictFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_فرّغ` | `serpyco.serializer.DictFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_كاستير` | `serpyco.serializer.Caster` | دالة |
| `سيربيكو_سيرياليزير_ويد_فيلد_ينكودير` | `serpyco.serializer.UuidFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.UuidFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_حمّل` | `serpyco.serializer.UuidFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_فرّغ` | `serpyco.serializer.UuidFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير` | `serpyco.serializer.IterableFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.IterableFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_حمّل` | `serpyco.serializer.IterableFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_فرّغ` | `serpyco.serializer.IterableFieldEncoder.dump` | دالة |
| `سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير` | `serpyco.serializer.EnumFieldEncoder` | دالة |
| `سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_جسون_ستشيما` | `serpyco.serializer.EnumFieldEncoder.json_schema` | دالة |
| `سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_حمّل` | `serpyco.serializer.EnumFieldEncoder.load` | دالة |
| `سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_فرّغ` | `serpyco.serializer.EnumFieldEncoder.dump` | دالة |
| `سيربيكو_فاليداتور_رابيد_جسون_فاليداتور` | `serpyco.validator.RapidJsonValidator` | دالة |
| `سيربيكو_فاليداتور_رابيد_جسون_فاليداتور_فاليدات` | `serpyco.validator.RapidJsonValidator.validate` | دالة |
| `سيربيكو_فاليداتور_رابيد_جسون_فاليداتور_فاليدات_جسون` | `serpyco.validator.RapidJsonValidator.validate_json` | دالة |
| `سيربيكو_فاليداتور_رابيد_جسون_ينكودير` | `serpyco.validator.RapidJsonEncoder` | دالة |
| `سيربيكو_فاليداتور_رابيد_جسون_ينكودير_افتراضي` | `serpyco.validator.RapidJsonEncoder.default` | دالة |
| `سيربيكو_فاليداتور_فاليداتور_ستشيما` | `serpyco.validator.ValidatorSchema` | دالة |
| `سيربيكو_فاليداتور_فاليداتيون_فيلور` | `serpyco.validator.ValidationFailure` | دالة |
| `سيربيكو_فاليداتور_مجرد_فاليداتور` | `serpyco.validator.AbstractValidator` | دالة |
| `سيربيكو_فاليداتور_مجرد_فاليداتور_جسون_ستشيما` | `serpyco.validator.AbstractValidator.json_schema` | دالة |
| `سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات` | `serpyco.validator.AbstractValidator.validate` | دالة |
| `سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات_جسون` | `serpyco.validator.AbstractValidator.validate_json` | دالة |
| `سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات_وسير` | `serpyco.validator.AbstractValidator.validate_user` | دالة |
| `سيربيكو_فو_فو` | `serpyco.foo.Foo` | دالة |
| `سيربيكو_مزخرف_بر_حمّل` | `serpyco.decorator.pre_load` | دالة |
| `سيربيكو_مزخرف_بر_فرّغ` | `serpyco.decorator.pre_dump` | دالة |
| `سيربيكو_مزخرف_بوست_حمّل` | `serpyco.decorator.post_load` | دالة |
| `سيربيكو_مزخرف_بوست_فرّغ` | `serpyco.decorator.post_dump` | دالة |
| `سيربيكو_مزخرف_مزخرف_نوع` | `serpyco.decorator.DecoratorType` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين` | `serpyco.mixin.SerializerMixin` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين_حمّل` | `serpyco.mixin.SerializerMixin.load` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين_حمّل_جسون` | `serpyco.mixin.SerializerMixin.load_json` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين_سيرياليزير` | `serpyco.mixin.SerializerMixin.serializer` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين_فرّغ` | `serpyco.mixin.SerializerMixin.dump` | دالة |
| `سيربيكو_ميكسين_سيرياليزير_ميكسين_فرّغ_جسون` | `serpyco.mixin.SerializerMixin.dump_json` | دالة |
| `سيربيكو_ينكودير_فيلد_ينكودير` | `serpyco.encoder.FieldEncoder` | دالة |
| `سيربيكو_ينكودير_فيلد_ينكودير_جسون_ستشيما` | `serpyco.encoder.FieldEncoder.json_schema` | دالة |
| `سيربيكو_ينكودير_فيلد_ينكودير_حمّل` | `serpyco.encoder.FieldEncoder.load` | دالة |
| `سيربيكو_ينكودير_فيلد_ينكودير_فرّغ` | `serpyco.encoder.FieldEncoder.dump` | دالة |
| `سيربيكو_مزخرف_مزخرف_نوع_POST_DUMP` | `serpyco.decorator.DecoratorType.POST_DUMP` | ثابت |
| `سيربيكو_مزخرف_مزخرف_نوع_POST_LOAD` | `serpyco.decorator.DecoratorType.POST_LOAD` | ثابت |
| `سيربيكو_مزخرف_مزخرف_نوع_PRE_DUMP` | `serpyco.decorator.DecoratorType.PRE_DUMP` | ثابت |
| `سيربيكو_مزخرف_مزخرف_نوع_PRE_LOAD` | `serpyco.decorator.DecoratorType.PRE_LOAD` | ثابت |
