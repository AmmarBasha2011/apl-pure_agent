Last updated: 2026-12-08

# مكتبة pure_agent للغة APL

مكتبة pure_agent للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pure_agent`.

## التثبيت

```
عمار مكتبة تحميل pure_agent
```

أو من داخل مشروعك:

```apl
استورد pure_agent
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pure_agent`، فلازم تكون متسطبة:

```
pip install pure_agent
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بور_اجينت_ألحق_مسجس_ألحق_مسج` | `pure_agent.append_msgs.append_msg` | دالة |
| `بور_اجينت_ألحق_مسجس_رول_كتكس` | `pure_agent.append_msgs.RoleCtx` | دالة |
| `بور_اجينت_اجينتس_أساس_اجينت` | `pure_agent.agents.BaseAgent` | دالة |
| `بور_اجينت_اجينتس_أساس_اجينت_جين` | `pure_agent.agents.BaseAgent.gen` | دالة |
| `بور_اجينت_تاسكس_تاسك` | `pure_agent.tasks.Task` | دالة |
| `بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور` | `pure_agent.tasks.MultiThreadExecutor` | دالة |
| `بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_اكتب_ثريد` | `pure_agent.tasks.MultiThreadExecutor.write_thread` | دالة |
| `بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_تاسك_غلاف` | `pure_agent.tasks.MultiThreadExecutor.task_wrapper` | دالة |
| `بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_سوبميت` | `pure_agent.tasks.MultiThreadExecutor.submit` | دالة |
| `بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_شوتدون` | `pure_agent.tasks.MultiThreadExecutor.shutdown` | دالة |
| `بور_اجينت_تولس_ريجيستير_تولس` | `pure_agent.tools.register_tools` | دالة |
| `بور_اجينت_تولس_فونك_اس_تول` | `pure_agent.tools.func_as_tool` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة` | `pure_agent.cache.LocalCache` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_إلى_جسون` | `pure_agent.cache.LocalCache.to_json` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_احذف` | `pure_agent.cache.LocalCache.delete` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_امسح` | `pure_agent.cache.LocalCache.clear` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_جلب` | `pure_agent.cache.LocalCache.get` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_ضبط` | `pure_agent.cache.LocalCache.set` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_عناصر_قاموس` | `pure_agent.cache.LocalCache.items_dict` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_مفاتيح` | `pure_agent.cache.LocalCache.keys` | دالة |
| `بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_يكسيستس` | `pure_agent.cache.LocalCache.exists` | دالة |
| `بور_اجينت_كلينت_افتح_AI_كلينت` | `pure_agent.client.OpenAIClient` | دالة |
| `بور_اجينت_كلينت_افتح_AI_كلينت_ريكويست` | `pure_agent.client.OpenAIClient.request` | دالة |
| `بور_اجينت_كومون_ثريد_ساف_قائمة` | `pure_agent.common.ThreadSafeList` | دالة |
| `بور_اجينت_كومون_ثريد_ساف_قائمة_ألحق` | `pure_agent.common.ThreadSafeList.append` | دالة |
| `بور_اجينت_كومون_ثريد_ساف_قائمة_امسح` | `pure_agent.common.ThreadSafeList.clear` | دالة |
| `بور_اجينت_كومون_ثريد_ساف_قائمة_جلب_قائمة` | `pure_agent.common.ThreadSafeList.get_list` | دالة |
| `بور_اجينت_كومون_سجل_ليفيل` | `pure_agent.common.LogLevel` | دالة |
| `بور_اجينت_كومون_سينجليتون` | `pure_agent.common.singleton` | دالة |
| `بور_اجينت_كومون_ليت_قاموس` | `pure_agent.common.LiteDict` | دالة |
| `بور_اجينت_وتيلس_بريتي_برينت_نيستيد` | `pure_agent.utils.pretty_print_nested` | دالة |
| `بور_اجينت_وتيلس_كومبوت_فريد_هاش` | `pure_agent.utils.compute_unique_hash` | دالة |
