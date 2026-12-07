"""مولّد تلقائياً — مكتبة serpyco لـ APL.

مكتبة serpyco للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية serpyco، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SERPYCO_FUNCS = {
    "سيربيكو_استثناء_أساس_سيربيكو_خطأ": "serpyco.exception.BaseSerpycoError",
    "سيربيكو_استثناء_ستشيما_خطأ": "serpyco.exception.SchemaError",
    "سيربيكو_استثناء_فاليداتيون_خطأ": "serpyco.exception.ValidationError",
    "سيربيكو_استثناء_نو_ينكودير_خطأ": "serpyco.exception.NoEncoderError",
    "سيربيكو_استثناء_نوت_A_بيانات_كلاس_خطأ": "serpyco.exception.NotADataClassError",
    "سيربيكو_ستشيما_افتراضي_جلب_ديفينيتيون_اسم": "serpyco.schema.default_get_definition_name",
    "سيربيكو_ستشيما_ستشيما_بويلدير": "serpyco.schema.SchemaBuilder",
    "سيربيكو_ستشيما_ستشيما_بويلدير_جسون_ستشيما": "serpyco.schema.SchemaBuilder.json_schema",
    "سيربيكو_ستشيما_ستشيما_بويلدير_ريجيستير_جلوبال_نوع": "serpyco.schema.SchemaBuilder.register_global_type",
    "سيربيكو_ستشيما_ستشيما_بويلدير_فيلد_فاليداتورس": "serpyco.schema.SchemaBuilder.field_validators",
    "سيربيكو_ستشيما_ستشيما_بويلدير_نيستيد_بويلديرس": "serpyco.schema.SchemaBuilder.nested_builders",
    "سيربيكو_ستشيما_ستشيما_بويلدير_ونريجيستير_جلوبال_نوع": "serpyco.schema.SchemaBuilder.unregister_global_type",
    "سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير": "serpyco.serializer.UnionFieldEncoder",
    "سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.UnionFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_حمّل": "serpyco.serializer.UnionFieldEncoder.load",
    "سيربيكو_سيرياليزير_اتحاد_فيلد_ينكودير_فرّغ": "serpyco.serializer.UnionFieldEncoder.dump",
    "سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير": "serpyco.serializer.DataClassFieldEncoder",
    "سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.DataClassFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_حمّل": "serpyco.serializer.DataClassFieldEncoder.load",
    "سيربيكو_سيرياليزير_بيانات_كلاس_فيلد_ينكودير_فرّغ": "serpyco.serializer.DataClassFieldEncoder.dump",
    "سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير": "serpyco.serializer.DataClassIterableFieldEncoder",
    "سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.DataClassIterableFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_حمّل": "serpyco.serializer.DataClassIterableFieldEncoder.load",
    "سيربيكو_سيرياليزير_بيانات_كلاس_يتيرابل_فيلد_ينكودير_فرّغ": "serpyco.serializer.DataClassIterableFieldEncoder.dump",
    "سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير": "serpyco.serializer.DateTimeFieldEncoder",
    "سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.DateTimeFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_حمّل": "serpyco.serializer.DateTimeFieldEncoder.load",
    "سيربيكو_سيرياليزير_تاريخ_وقت_فيلد_ينكودير_فرّغ": "serpyco.serializer.DateTimeFieldEncoder.dump",
    "سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير": "serpyco.serializer.FixedTupleFieldEncoder",
    "سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.FixedTupleFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_حمّل": "serpyco.serializer.FixedTupleFieldEncoder.load",
    "سيربيكو_سيرياليزير_ثابت_صف_فيلد_ينكودير_فرّغ": "serpyco.serializer.FixedTupleFieldEncoder.dump",
    "سيربيكو_سيرياليزير_سيرياليزير": "serpyco.serializer.Serializer",
    "سيربيكو_سيرياليزير_سيرياليزير_جسون_ستشيما": "serpyco.serializer.Serializer.json_schema",
    "سيربيكو_سيرياليزير_سيرياليزير_جلب_قاموس_مسار": "serpyco.serializer.Serializer.get_dict_path",
    "سيربيكو_سيرياليزير_سيرياليزير_جلب_وبجيكت_مسار": "serpyco.serializer.Serializer.get_object_path",
    "سيربيكو_سيرياليزير_سيرياليزير_حمّل": "serpyco.serializer.Serializer.load",
    "سيربيكو_سيرياليزير_سيرياليزير_حمّل_جسون": "serpyco.serializer.Serializer.load_json",
    "سيربيكو_سيرياليزير_سيرياليزير_داتاكلاس": "serpyco.serializer.Serializer.dataclass",
    "سيربيكو_سيرياليزير_سيرياليزير_ريجيستير_جلوبال_نوع": "serpyco.serializer.Serializer.register_global_type",
    "سيربيكو_سيرياليزير_سيرياليزير_فرّغ": "serpyco.serializer.Serializer.dump",
    "سيربيكو_سيرياليزير_سيرياليزير_فرّغ_جسون": "serpyco.serializer.Serializer.dump_json",
    "سيربيكو_سيرياليزير_سيرياليزير_فيلد": "serpyco.serializer.SerializerField",
    "سيربيكو_سيرياليزير_سيرياليزير_ونريجيستير_جلوبال_نوع": "serpyco.serializer.Serializer.unregister_global_type",
    "سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير": "serpyco.serializer.DictFieldEncoder",
    "سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.DictFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_حمّل": "serpyco.serializer.DictFieldEncoder.load",
    "سيربيكو_سيرياليزير_قاموس_فيلد_ينكودير_فرّغ": "serpyco.serializer.DictFieldEncoder.dump",
    "سيربيكو_سيرياليزير_كاستير": "serpyco.serializer.Caster",
    "سيربيكو_سيرياليزير_ويد_فيلد_ينكودير": "serpyco.serializer.UuidFieldEncoder",
    "سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.UuidFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_حمّل": "serpyco.serializer.UuidFieldEncoder.load",
    "سيربيكو_سيرياليزير_ويد_فيلد_ينكودير_فرّغ": "serpyco.serializer.UuidFieldEncoder.dump",
    "سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير": "serpyco.serializer.IterableFieldEncoder",
    "سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.IterableFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_حمّل": "serpyco.serializer.IterableFieldEncoder.load",
    "سيربيكو_سيرياليزير_يتيرابل_فيلد_ينكودير_فرّغ": "serpyco.serializer.IterableFieldEncoder.dump",
    "سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير": "serpyco.serializer.EnumFieldEncoder",
    "سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_جسون_ستشيما": "serpyco.serializer.EnumFieldEncoder.json_schema",
    "سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_حمّل": "serpyco.serializer.EnumFieldEncoder.load",
    "سيربيكو_سيرياليزير_ينوم_فيلد_ينكودير_فرّغ": "serpyco.serializer.EnumFieldEncoder.dump",
    "سيربيكو_فاليداتور_رابيد_جسون_فاليداتور": "serpyco.validator.RapidJsonValidator",
    "سيربيكو_فاليداتور_رابيد_جسون_فاليداتور_فاليدات": "serpyco.validator.RapidJsonValidator.validate",
    "سيربيكو_فاليداتور_رابيد_جسون_فاليداتور_فاليدات_جسون": "serpyco.validator.RapidJsonValidator.validate_json",
    "سيربيكو_فاليداتور_رابيد_جسون_ينكودير": "serpyco.validator.RapidJsonEncoder",
    "سيربيكو_فاليداتور_رابيد_جسون_ينكودير_افتراضي": "serpyco.validator.RapidJsonEncoder.default",
    "سيربيكو_فاليداتور_فاليداتور_ستشيما": "serpyco.validator.ValidatorSchema",
    "سيربيكو_فاليداتور_فاليداتيون_فيلور": "serpyco.validator.ValidationFailure",
    "سيربيكو_فاليداتور_مجرد_فاليداتور": "serpyco.validator.AbstractValidator",
    "سيربيكو_فاليداتور_مجرد_فاليداتور_جسون_ستشيما": "serpyco.validator.AbstractValidator.json_schema",
    "سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات": "serpyco.validator.AbstractValidator.validate",
    "سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات_جسون": "serpyco.validator.AbstractValidator.validate_json",
    "سيربيكو_فاليداتور_مجرد_فاليداتور_فاليدات_وسير": "serpyco.validator.AbstractValidator.validate_user",
    "سيربيكو_فو_فو": "serpyco.foo.Foo",
    "سيربيكو_مزخرف_بر_حمّل": "serpyco.decorator.pre_load",
    "سيربيكو_مزخرف_بر_فرّغ": "serpyco.decorator.pre_dump",
    "سيربيكو_مزخرف_بوست_حمّل": "serpyco.decorator.post_load",
    "سيربيكو_مزخرف_بوست_فرّغ": "serpyco.decorator.post_dump",
    "سيربيكو_مزخرف_مزخرف_نوع": "serpyco.decorator.DecoratorType",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين": "serpyco.mixin.SerializerMixin",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين_حمّل": "serpyco.mixin.SerializerMixin.load",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين_حمّل_جسون": "serpyco.mixin.SerializerMixin.load_json",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين_سيرياليزير": "serpyco.mixin.SerializerMixin.serializer",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين_فرّغ": "serpyco.mixin.SerializerMixin.dump",
    "سيربيكو_ميكسين_سيرياليزير_ميكسين_فرّغ_جسون": "serpyco.mixin.SerializerMixin.dump_json",
    "سيربيكو_ينكودير_فيلد_ينكودير": "serpyco.encoder.FieldEncoder",
    "سيربيكو_ينكودير_فيلد_ينكودير_جسون_ستشيما": "serpyco.encoder.FieldEncoder.json_schema",
    "سيربيكو_ينكودير_فيلد_ينكودير_حمّل": "serpyco.encoder.FieldEncoder.load",
    "سيربيكو_ينكودير_فيلد_ينكودير_فرّغ": "serpyco.encoder.FieldEncoder.dump",
}

SERPYCO_CONSTS = {
    "سيربيكو_مزخرف_مزخرف_نوع_POST_DUMP": "serpyco.decorator.DecoratorType.POST_DUMP",
    "سيربيكو_مزخرف_مزخرف_نوع_POST_LOAD": "serpyco.decorator.DecoratorType.POST_LOAD",
    "سيربيكو_مزخرف_مزخرف_نوع_PRE_DUMP": "serpyco.decorator.DecoratorType.PRE_DUMP",
    "سيربيكو_مزخرف_مزخرف_نوع_PRE_LOAD": "serpyco.decorator.DecoratorType.PRE_LOAD",
}

IMPORT_MODULES = ['serpyco', 'serpyco.decorator', 'serpyco.encoder', 'serpyco.exception', 'serpyco.field', 'serpyco.foo', 'serpyco.mixin', 'serpyco.schema', 'serpyco.serializer', 'serpyco.validator']
IMPORT_CHECK = r"(?<![\w.])(?:serpyco)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SERPYCO_HELP = [
    "# serpyco - مكتبة serpyco للغة APL",
]

_SERPYCO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _serpyco_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SERPYCO_CONSTS:
        return SERPYCO_CONSTS[word]
    if word in SERPYCO_FUNCS:
        return SERPYCO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SERPYCO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SERPYCO_TOKEN.sub(_serpyco_replace, text)
