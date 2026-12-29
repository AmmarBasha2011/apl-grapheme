Last updated: 2026-12-04

# مكتبة grapheme للغة APL

مكتبة grapheme للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `grapheme`.

## التثبيت

```
عمار مكتبة تحميل grapheme
```

أو من داخل مشروعك:

```apl
استورد grapheme
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `grapheme`، فلازم تكون متسطبة:

```
pip install grapheme
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 32، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرافيم_ابي_جرافيم_لينجثس` | `grapheme.api.grapheme_lengths` | دالة |
| `جرافيم_ابي_جرافيميس` | `grapheme.api.graphemes` | دالة |
| `جرافيم_ابي_ساف_قسّم_فهرس` | `grapheme.api.safe_split_index` | دالة |
| `جرافيم_ابي_ستارتسويث` | `grapheme.api.startswith` | دالة |
| `جرافيم_ابي_شريحة` | `grapheme.api.slice` | دالة |
| `جرافيم_ابي_طول` | `grapheme.api.length` | دالة |
| `جرافيم_ابي_يحتوي` | `grapheme.api.contains` | دالة |
| `جرافيم_ابي_يندسويث` | `grapheme.api.endswith` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_جرافيم_بروبيرتي_جمّع` | `grapheme.grapheme_property_group.GraphemePropertyGroup` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_جلب_جمّع` | `grapheme.grapheme_property_group.get_group` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_جلب_جمّع_ورد` | `grapheme.grapheme_property_group.get_group_ord` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود` | `grapheme.grapheme_property_group.ContainerNode` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود_أضف` | `grapheme.grapheme_property_group.ContainerNode.add` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_كونتينير_نود_جلب_قيمة` | `grapheme.grapheme_property_group.ContainerNode.get_value` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_ليف_نود` | `grapheme.grapheme_property_group.LeafNode` | دالة |
| `جرافيم_جرافيم_بروبيرتي_جمّع_ليف_نود_جلب_قيمة` | `grapheme.grapheme_property_group.LeafNode.get_value` | دالة |
| `جرافيم_فيندير_FSM` | `grapheme.finder.FSM` | دالة |
| `جرافيم_فيندير_FSM_افتراضي` | `grapheme.finder.FSM.default` | دالة |
| `جرافيم_فيندير_FSM_افتراضي_التالي_حالة` | `grapheme.finder.FSM.default_next_state` | دالة |
| `جرافيم_فيندير_FSM_بريبيند` | `grapheme.finder.FSM.prepend` | دالة |
| `جرافيم_فيندير_FSM_ري` | `grapheme.finder.FSM.ri` | دالة |
| `جرافيم_فيندير_FSM_كر` | `grapheme.finder.FSM.cr` | دالة |
| `جرافيم_فيندير_FSM_لف_ور_كونترول` | `grapheme.finder.FSM.lf_or_control` | دالة |
| `جرافيم_فيندير_FSM_هانجول_ل` | `grapheme.finder.FSM.hangul_l` | دالة |
| `جرافيم_فيندير_FSM_هانجول_لف_ور_ف` | `grapheme.finder.FSM.hangul_lv_or_v` | دالة |
| `جرافيم_فيندير_FSM_هانجول_لفت_ور_ت` | `grapheme.finder.FSM.hangul_lvt_or_t` | دالة |
| `جرافيم_فيندير_FSM_يموجي` | `grapheme.finder.FSM.emoji` | دالة |
| `جرافيم_فيندير_FSM_يموجي_زجو` | `grapheme.finder.FSM.emoji_zjw` | دالة |
| `جرافيم_فيندير_بريك_بوسيبيليتي` | `grapheme.finder.BreakPossibility` | دالة |
| `جرافيم_فيندير_جرافيم_مكرر` | `grapheme.finder.GraphemeIterator` | دالة |
| `جرافيم_فيندير_جلب_آخر_سيرتين_بريك_فهرس` | `grapheme.finder.get_last_certain_break_index` | دالة |
| `جرافيم_فيندير_جلب_بريك_بوسيبيليتي` | `grapheme.finder.get_break_possibility` | دالة |
| `جرافيم_ابي_ونيكود_فيرسيون` | `grapheme.api.UNICODE_VERSION` | ثابت |
| `جرافيم_جرافيم_بروبيرتي_جمّع_كومون_OTHER_GROUP_CHARS` | `grapheme.grapheme_property_group.COMMON_OTHER_GROUP_CHARS` | ثابت |
| `جرافيم_ونيكود_فيرسيون` | `grapheme.UNICODE_VERSION` | ثابت |
