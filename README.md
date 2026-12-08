# مكتبة lockup للغة APL

مكتبة lockup للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `lockup`.

## التثبيت

```
عمار مكتبة تحميل lockup
```

أو من داخل مشروعك:

```apl
استورد lockup
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `lockup`، فلازم تكون متسطبة:

```
pip install lockup
```

## الكلمات اللي بتضيفها

**56 عنصراً عربياً** (الدوال: 56، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوكوب_ريفليكتيون_ريسيجن_كلاس_فاكتوري` | `lockup.reflection.reassign_class_factory` | دالة |
| `لوكوب_فاكتوريس_إنشاء_ناميسباك` | `lockup.factories.create_namespace` | دالة |
| `لوكوب_فاكتوريس_كلاس` | `lockup.factories.Class` | دالة |
| `لوكوب_فاكتوريس_ناميسباك_كلاس` | `lockup.factories.NamespaceClass` | دالة |
| `لوكوب_فاليداتورس_فاليدات_اتريبوت_اسم` | `lockup.validators.validate_attribute_name` | دالة |
| `لوكوب_فاليداتورس_فاليدات_اتريبوت_يكسيستينك` | `lockup.validators.validate_attribute_existence` | دالة |
| `لوكوب_فاليداتورس_فاليدات_اتريبوت_ينفوكابيليتي` | `lockup.validators.validate_attribute_invocability` | دالة |
| `لوكوب_فاليداتورس_فاليدات_ارجومينت_كلاس` | `lockup.validators.validate_argument_class` | دالة |
| `لوكوب_فاليداتورس_فاليدات_ارجومينت_ينفوكابيليتي` | `lockup.validators.validate_argument_invocability` | دالة |
| `لوكوب_فيسيبيليتي_سيليكت_بوبليك_اتريبوتيس` | `lockup.visibility.select_public_attributes` | دالة |
| `لوكوب_فيسيبيليتي_هل_بوبليك_اسم` | `lockup.visibility.is_public_name` | دالة |
| `لوكوب_فيسيبيليتي_هل_بوبليك_ور_وبيراتيونال_اسم` | `lockup.visibility.is_public_or_operational_name` | دالة |
| `لوكوب_فيسيبيليتي_هل_وبيراتيونال_اسم` | `lockup.visibility.is_operational_name` | دالة |
| `لوكوب_مودول_ريكلاسيفي_مودول` | `lockup.module.reclassify_module` | دالة |
| `لوكوب_مودول_مودول` | `lockup.module.Module` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_ابيكس_باكاج_اسم` | `lockup.nomenclature.calculate_apex_package_name` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_اتريبوت_لابيل` | `lockup.nomenclature.calculate_attribute_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_ارجومينت_لابيل` | `lockup.nomenclature.calculate_argument_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_راوتين_لابيل` | `lockup.nomenclature.calculate_routine_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_كلاس_لابيل` | `lockup.nomenclature.calculate_class_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_لابيل` | `lockup.nomenclature.calculate_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_مودول_لابيل` | `lockup.nomenclature.calculate_module_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_ينستانك_لابيل` | `lockup.nomenclature.calculate_instance_label` | دالة |
| `لوكوب_نومينكلاتور_كالكولات_ينفوكابل_لابيل` | `lockup.nomenclature.calculate_invocable_label` | دالة |
| `لوكوب_نومينكلاتور_مودول_كواليفي_كلاس_اسم` | `lockup.nomenclature.module_qualify_class_name` | دالة |
| `لوكوب_نومينكلاتور_هل_بيثون_يدينتيفير` | `lockup.nomenclature.is_python_identifier` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_اسم_يليجاليتي_استثناء` | `lockup.exceptionality.our_factories.create_attribute_name_illegality_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_نونيكسيستينك_استثناء` | `lockup.exceptionality.our_factories.create_attribute_nonexistence_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_نونينفوكابيليتي_استثناء` | `lockup.exceptionality.our_factories.create_attribute_noninvocability_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_يموتابيليتي_استثناء` | `lockup.exceptionality.our_factories.create_attribute_immutability_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_اتريبوت_ينديليبيليتي_استثناء` | `lockup.exceptionality.our_factories.create_attribute_indelibility_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ارجومينت_فاليداتيون_استثناء` | `lockup.exceptionality.our_factories.create_argument_validation_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ريتورن_فاليداتيون_استثناء` | `lockup.exceptionality.our_factories.create_return_validation_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_فوجيتيف_ابريهينسيون_استثناء` | `lockup.exceptionality.our_factories.create_fugitive_apprehension_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_كلاس_اتريبوت_ريجيكتيون_استثناء` | `lockup.exceptionality.our_factories.create_class_attribute_rejection_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يمبليمينتاتيون_ابسينك_استثناء` | `lockup.exceptionality.our_factories.create_implementation_absence_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يمبيرميسيبل_ينستانتياتيون_استثناء` | `lockup.exceptionality.our_factories.create_impermissible_instantiation_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_يناكسيسيبل_ينتيتي_استثناء` | `lockup.exceptionality.our_factories.create_inaccessible_entity_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ينفاليد_حالة_استثناء` | `lockup.exceptionality.our_factories.create_invalid_state_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_إنشاء_ينفوكاتيون_فاليداتيون_استثناء` | `lockup.exceptionality.our_factories.create_invocation_validation_exception` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_بروفيد_استثناء_فاكتوري` | `lockup.exceptionality.our_factories.provide_exception_factory` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_بروفيد_استثناء_كلاس` | `lockup.exceptionality.our_factories.provide_exception_class` | دالة |
| `لوكوب_يكسيبتيوناليتي_اور_فاكتوريس_يكسترا_بيانات` | `lockup.exceptionality.our_factories.ExtraData` | دالة |
| `لوكوب_يكسيبتيوناليتي_جينيرال_ينتيرسيبت_استثناء_فاكتوري_بروفيدير` | `lockup.exceptionality.general.intercept_exception_factory_provider` | دالة |
| `لوكوب_يكسيبتيوناليتي_جينيرال_ينتيرسيبت_استثناء_كلاس_بروفيدير` | `lockup.exceptionality.general.intercept_exception_class_provider` | دالة |
| `لوكوب_يكسيبتيونس_ابسينت_يمبليمينتاتيون` | `lockup.exceptions.AbsentImplementation` | دالة |
| `لوكوب_يكسيبتيونس_ومنيكسيبتيون` | `lockup.exceptions.Omniexception` | دالة |
| `لوكوب_يكسيبتيونس_يمبيرميسيبل_اتريبوت_وبيراتيون` | `lockup.exceptions.ImpermissibleAttributeOperation` | دالة |
| `لوكوب_يكسيبتيونس_يمبيرميسيبل_وبيراتيون` | `lockup.exceptions.ImpermissibleOperation` | دالة |
| `لوكوب_يكسيبتيونس_يناكسيسيبل_اتريبوت` | `lockup.exceptions.InaccessibleAttribute` | دالة |
| `لوكوب_يكسيبتيونس_ينفاليد_حالة` | `lockup.exceptions.InvalidState` | دالة |
| `لوكوب_يكسيبتيونس_ينفاليد_وبيراتيون` | `lockup.exceptions.InvalidOperation` | دالة |
| `لوكوب_يكسيبتيونس_ينكوريكت_بيانات` | `lockup.exceptions.IncorrectData` | دالة |
| `لوكوب_ينتيرسيبتيون_إنشاء_ينتيرسيبتيون_مزخرف` | `lockup.interception.create_interception_decorator` | دالة |
| `لوكوب_ينتيرسيبتيون_اور_فوجيتيف_استثناء_ابريهيندير` | `lockup.interception.our_fugitive_exception_apprehender` | دالة |
| `لوكوب_ينتيرسيبتيون_ينتيرسيبت_فوجيتيف_استثناء_ابريهيندير` | `lockup.interception.intercept_fugitive_exception_apprehender` | دالة |
