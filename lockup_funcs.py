"""مولّد تلقائياً — مكتبة lockup لـ APL.

مكتبة lockup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية lockup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOCKUP_FUNCS = {
    "لوكوب_ريفليكتيون_ريسيجن_كلاس_فاكتوري": "lockup.reflection.reassign_class_factory",
    "لوكوب_فاكتوريس_إنشاء_ناميسباك": "lockup.factories.create_namespace",
    "لوكوب_فاكتوريس_كلاس": "lockup.factories.Class",
    "لوكوب_فاكتوريس_ناميسباك_كلاس": "lockup.factories.NamespaceClass",
    "لوكوب_فاليداتورس_فاليدات_اتريبوت_اسم": "lockup.validators.validate_attribute_name",
    "لوكوب_فاليداتورس_فاليدات_اتريبوت_يكسيستينك": "lockup.validators.validate_attribute_existence",
    "لوكوب_فاليداتورس_فاليدات_اتريبوت_ينفوكابيليتي": "lockup.validators.validate_attribute_invocability",
    "لوكوب_فاليداتورس_فاليدات_ارجومينت_كلاس": "lockup.validators.validate_argument_class",
    "لوكوب_فاليداتورس_فاليدات_ارجومينت_ينفوكابيليتي": "lockup.validators.validate_argument_invocability",
    "لوكوب_فيسيبيليتي_سيليكت_بوبليك_اتريبوتيس": "lockup.visibility.select_public_attributes",
    "لوكوب_فيسيبيليتي_هل_بوبليك_اسم": "lockup.visibility.is_public_name",
    "لوكوب_فيسيبيليتي_هل_بوبليك_ور_وبيراتيونال_اسم": "lockup.visibility.is_public_or_operational_name",
    "لوكوب_فيسيبيليتي_هل_وبيراتيونال_اسم": "lockup.visibility.is_operational_name",
    "لوكوب_مودول_ريكلاسيفي_مودول": "lockup.module.reclassify_module",
    "لوكوب_مودول_مودول": "lockup.module.Module",
    "لوكوب_نومينكلاتور_كالكولات_ابيكس_باكاج_اسم": "lockup.nomenclature.calculate_apex_package_name",
    "لوكوب_نومينكلاتور_كالكولات_اتريبوت_لابيل": "lockup.nomenclature.calculate_attribute_label",
    "لوكوب_نومينكلاتور_كالكولات_ارجومينت_لابيل": "lockup.nomenclature.calculate_argument_label",
    "لوكوب_نومينكلاتور_كالكولات_راوتين_لابيل": "lockup.nomenclature.calculate_routine_label",
    "لوكوب_نومينكلاتور_كالكولات_كلاس_لابيل": "lockup.nomenclature.calculate_class_label",
    "لوكوب_نومينكلاتور_كالكولات_لابيل": "lockup.nomenclature.calculate_label",
    "لوكوب_نومينكلاتور_كالكولات_مودول_لابيل": "lockup.nomenclature.calculate_module_label",
    "لوكوب_نومينكلاتور_كالكولات_ينستانك_لابيل": "lockup.nomenclature.calculate_instance_label",
    "لوكوب_نومينكلاتور_كالكولات_ينفوكابل_لابيل": "lockup.nomenclature.calculate_invocable_label",
    "لوكوب_نومينكلاتور_مودول_كواليفي_كلاس_اسم": "lockup.nomenclature.module_qualify_class_name",
    "لوكوب_نومينكلاتور_هل_بيثون_يدينتيفير": "lockup.nomenclature.is_python_identifier",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_اسم_يليجاليتي_استثناء": "lockup.exceptionality.our_factories.create_attribute_name_illegality_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_نونيكسيستينك_استثناء": "lockup.exceptionality.our_factories.create_attribute_nonexistence_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_نونينفوكابيليتي_استثناء": "lockup.exceptionality.our_factories.create_attribute_noninvocability_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_يموتابيليتي_استثناء": "lockup.exceptionality.our_factories.create_attribute_immutability_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_ينديليبيليتي_استثناء": "lockup.exceptionality.our_factories.create_attribute_indelibility_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ارجومينت_فاليداتيون_استثناء": "lockup.exceptionality.our_factories.create_argument_validation_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ريتورن_فاليداتيون_استثناء": "lockup.exceptionality.our_factories.create_return_validation_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_فوجيتيف_ابريهينسيون_استثناء": "lockup.exceptionality.our_factories.create_fugitive_apprehension_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_كلاس_اتريبوت_ريجيكتيون_استثناء": "lockup.exceptionality.our_factories.create_class_attribute_rejection_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يمبليمينتاتيون_ابسينك_استثناء": "lockup.exceptionality.our_factories.create_implementation_absence_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يمبيرميسيبل_ينستانتياتيون_استثناء": "lockup.exceptionality.our_factories.create_impermissible_instantiation_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يناكسيسيبل_ينتيتي_استثناء": "lockup.exceptionality.our_factories.create_inaccessible_entity_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ينفاليد_حالة_استثناء": "lockup.exceptionality.our_factories.create_invalid_state_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ينفوكاتيون_فاليداتيون_استثناء": "lockup.exceptionality.our_factories.create_invocation_validation_exception",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_بروفيد_استثناء_فاكتوري": "lockup.exceptionality.our_factories.provide_exception_factory",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_بروفيد_استثناء_كلاس": "lockup.exceptionality.our_factories.provide_exception_class",
    "لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_يكسترا_بيانات": "lockup.exceptionality.our_factories.ExtraData",
    "لوكوب_يكسيبتيوناليتي_جينيرال_ينتيرسيبت_استثناء_فاكتوري_بروفيدير": "lockup.exceptionality.general.intercept_exception_factory_provider",
    "لوكوب_يكسيبتيوناليتي_جينيرال_ينتيرسيبت_استثناء_كلاس_بروفيدير": "lockup.exceptionality.general.intercept_exception_class_provider",
    "لوكوب_يكسيبتيونس_ابسينت_يمبليمينتاتيون": "lockup.exceptions.AbsentImplementation",
    "لوكوب_يكسيبتيونس_ومنيكسيبتيون": "lockup.exceptions.Omniexception",
    "لوكوب_يكسيبتيونس_يمبيرميسيبل_اتريبوت_وبيراتيون": "lockup.exceptions.ImpermissibleAttributeOperation",
    "لوكوب_يكسيبتيونس_يمبيرميسيبل_وبيراتيون": "lockup.exceptions.ImpermissibleOperation",
    "لوكوب_يكسيبتيونس_يناكسيسيبل_اتريبوت": "lockup.exceptions.InaccessibleAttribute",
    "لوكوب_يكسيبتيونس_ينفاليد_حالة": "lockup.exceptions.InvalidState",
    "لوكوب_يكسيبتيونس_ينفاليد_وبيراتيون": "lockup.exceptions.InvalidOperation",
    "لوكوب_يكسيبتيونس_ينكوريكت_بيانات": "lockup.exceptions.IncorrectData",
    "لوكوب_ينتيرسيبتيون_إنشاء_ينتيرسيبتيون_مزخرف": "lockup.interception.create_interception_decorator",
    "لوكوب_ينتيرسيبتيون_اور_فوجيتيف_استثناء_ابريهيندير": "lockup.interception.our_fugitive_exception_apprehender",
    "لوكوب_ينتيرسيبتيون_ينتيرسيبت_فوجيتيف_استثناء_ابريهيندير": "lockup.interception.intercept_fugitive_exception_apprehender",
}

LOCKUP_CONSTS = {
}

IMPORT_MODULES = ['lockup', 'lockup.exceptionality.general', 'lockup.exceptionality.our_factories', 'lockup.exceptions', 'lockup.factories', 'lockup.interception', 'lockup.module', 'lockup.nomenclature', 'lockup.reflection', 'lockup.validators', 'lockup.visibility']
IMPORT_CHECK = r"(?<![\w.])(?:lockup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOCKUP_HELP = [
    "# lockup - مكتبة lockup للغة APL",
]

_LOCKUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _lockup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOCKUP_CONSTS:
        return LOCKUP_CONSTS[word]
    if word in LOCKUP_FUNCS:
        return LOCKUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOCKUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOCKUP_TOKEN.sub(_lockup_replace, text)
