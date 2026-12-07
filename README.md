# مكتبة packvers للغة APL

مكتبة packvers للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `packvers`.

## التثبيت

```
عمار مكتبة تحميل packvers
```

أو من داخل مشروعك:

```apl
استورد packvers
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `packvers`، فلازم تكون متسطبة:

```
pip install packvers
```

## الكلمات اللي بتضيفها

**48 عنصراً عربياً** (الدوال: 47، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باكفيرس_تاجس_بارس_تاج` | `packvers.tags.parse_tag` | دالة |
| `باكفيرس_تاجس_بلاتفورم_تاجس` | `packvers.tags.platform_tags` | دالة |
| `باكفيرس_تاجس_تاج` | `packvers.tags.Tag` | دالة |
| `باكفيرس_تاجس_جينيريك_تاجس` | `packvers.tags.generic_tags` | دالة |
| `باكفيرس_تاجس_سيس_تاجس` | `packvers.tags.sys_tags` | دالة |
| `باكفيرس_تاجس_كبيثون_تاجس` | `packvers.tags.cpython_tags` | دالة |
| `باكفيرس_تاجس_كومباتيبل_تاجس` | `packvers.tags.compatible_tags` | دالة |
| `باكفيرس_تاجس_ماك_بلاتفورمس` | `packvers.tags.mac_platforms` | دالة |
| `باكفيرس_تاجس_ينتيربريتير_اسم` | `packvers.tags.interpreter_name` | دالة |
| `باكفيرس_تاجس_ينتيربريتير_فيرسيون` | `packvers.tags.interpreter_version` | دالة |
| `باكفيرس_ريكويريمينتس_ريكويريمينت` | `packvers.requirements.Requirement` | دالة |
| `باكفيرس_ريكويريمينتس_ينفاليد_ريكويريمينت` | `packvers.requirements.InvalidRequirement` | دالة |
| `باكفيرس_سبيسيفيرس_أساس_سبيسيفير` | `packvers.specifiers.BaseSpecifier` | دالة |
| `باكفيرس_سبيسيفيرس_أساس_سبيسيفير_صفّي` | `packvers.specifiers.BaseSpecifier.filter` | دالة |
| `باكفيرس_سبيسيفيرس_أساس_سبيسيفير_يحتوي` | `packvers.specifiers.BaseSpecifier.contains` | دالة |
| `باكفيرس_سبيسيفيرس_سبيسيفير` | `packvers.specifiers.Specifier` | دالة |
| `باكفيرس_سبيسيفيرس_سبيسيفير_ضبط` | `packvers.specifiers.SpecifierSet` | دالة |
| `باكفيرس_سبيسيفيرس_سبيسيفير_ضبط_صفّي` | `packvers.specifiers.SpecifierSet.filter` | دالة |
| `باكفيرس_سبيسيفيرس_سبيسيفير_ضبط_يحتوي` | `packvers.specifiers.SpecifierSet.contains` | دالة |
| `باكفيرس_سبيسيفيرس_ليجاسي_سبيسيفير` | `packvers.specifiers.LegacySpecifier` | دالة |
| `باكفيرس_سبيسيفيرس_ينفاليد_سبيسيفير` | `packvers.specifiers.InvalidSpecifier` | دالة |
| `باكفيرس_فيرسيون_بارس` | `packvers.version.parse` | دالة |
| `باكفيرس_فيرسيون_فيرسيون` | `packvers.version.Version` | دالة |
| `باكفيرس_فيرسيون_ليجاسي_فيرسيون` | `packvers.version.LegacyVersion` | دالة |
| `باكفيرس_فيرسيون_ينفاليد_فيرسيون` | `packvers.version.InvalidVersion` | دالة |
| `باكفيرس_ماركيرس_افتراضي_ينفيرونمينت` | `packvers.markers.default_environment` | دالة |
| `باكفيرس_ماركيرس_فاريابل` | `packvers.markers.Variable` | دالة |
| `باكفيرس_ماركيرس_فاريابل_سيرياليز` | `packvers.markers.Variable.serialize` | دالة |
| `باكفيرس_ماركيرس_فورمات_فول_فيرسيون` | `packvers.markers.format_full_version` | دالة |
| `باكفيرس_ماركيرس_قيمة` | `packvers.markers.Value` | دالة |
| `باكفيرس_ماركيرس_قيمة_سيرياليز` | `packvers.markers.Value.serialize` | دالة |
| `باكفيرس_ماركيرس_ماركير` | `packvers.markers.Marker` | دالة |
| `باكفيرس_ماركيرس_ماركير_يفالوات` | `packvers.markers.Marker.evaluate` | دالة |
| `باكفيرس_ماركيرس_نود` | `packvers.markers.Node` | دالة |
| `باكفيرس_ماركيرس_نود_سيرياليز` | `packvers.markers.Node.serialize` | دالة |
| `باكفيرس_ماركيرس_وب` | `packvers.markers.Op` | دالة |
| `باكفيرس_ماركيرس_وب_سيرياليز` | `packvers.markers.Op.serialize` | دالة |
| `باكفيرس_ماركيرس_ونديفينيد` | `packvers.markers.Undefined` | دالة |
| `باكفيرس_ماركيرس_ونديفينيد_كومباريسون` | `packvers.markers.UndefinedComparison` | دالة |
| `باكفيرس_ماركيرس_ونديفينيد_ينفيرونمينت_اسم` | `packvers.markers.UndefinedEnvironmentName` | دالة |
| `باكفيرس_ماركيرس_ينفاليد_ماركير` | `packvers.markers.InvalidMarker` | دالة |
| `باكفيرس_وتيلس_بارس_سديست_فيلينام` | `packvers.utils.parse_sdist_filename` | دالة |
| `باكفيرس_وتيلس_بارس_وهيل_فيلينام` | `packvers.utils.parse_wheel_filename` | دالة |
| `باكفيرس_وتيلس_كانونيكاليز_اسم` | `packvers.utils.canonicalize_name` | دالة |
| `باكفيرس_وتيلس_كانونيكاليز_فيرسيون` | `packvers.utils.canonicalize_version` | دالة |
| `باكفيرس_وتيلس_ينفاليد_سديست_فيلينام` | `packvers.utils.InvalidSdistFilename` | دالة |
| `باكفيرس_وتيلس_ينفاليد_وهيل_فيلينام` | `packvers.utils.InvalidWheelFilename` | دالة |
| `باكفيرس_فيرسيون_فيرسيون_باتيرن` | `packvers.version.VERSION_PATTERN` | ثابت |
