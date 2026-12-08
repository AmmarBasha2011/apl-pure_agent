"""مولّد تلقائياً — مكتبة pure_agent لـ APL.

مكتبة pure_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pure_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURE_AGENT_FUNCS = {
    "بور_اجينت_ألحق_مسجس_ألحق_مسج": "pure_agent.append_msgs.append_msg",
    "بور_اجينت_ألحق_مسجس_رول_كتكس": "pure_agent.append_msgs.RoleCtx",
    "بور_اجينت_اجينتس_أساس_اجينت": "pure_agent.agents.BaseAgent",
    "بور_اجينت_اجينتس_أساس_اجينت_جين": "pure_agent.agents.BaseAgent.gen",
    "بور_اجينت_تاسكس_تاسك": "pure_agent.tasks.Task",
    "بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور": "pure_agent.tasks.MultiThreadExecutor",
    "بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_اكتب_ثريد": "pure_agent.tasks.MultiThreadExecutor.write_thread",
    "بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_تاسك_غلاف": "pure_agent.tasks.MultiThreadExecutor.task_wrapper",
    "بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_سوبميت": "pure_agent.tasks.MultiThreadExecutor.submit",
    "بور_اجينت_تاسكس_مولتي_ثريد_يكسيكوتور_شوتدون": "pure_agent.tasks.MultiThreadExecutor.shutdown",
    "بور_اجينت_تولس_ريجيستير_تولس": "pure_agent.tools.register_tools",
    "بور_اجينت_تولس_فونك_اس_تول": "pure_agent.tools.func_as_tool",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة": "pure_agent.cache.LocalCache",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_إلى_جسون": "pure_agent.cache.LocalCache.to_json",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_احذف": "pure_agent.cache.LocalCache.delete",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_امسح": "pure_agent.cache.LocalCache.clear",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_جلب": "pure_agent.cache.LocalCache.get",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_ضبط": "pure_agent.cache.LocalCache.set",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_عناصر_قاموس": "pure_agent.cache.LocalCache.items_dict",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_مفاتيح": "pure_agent.cache.LocalCache.keys",
    "بور_اجينت_ذاكرة_مؤقتة_لوكال_ذاكرة_مؤقتة_يكسيستس": "pure_agent.cache.LocalCache.exists",
    "بور_اجينت_كلينت_افتح_AI_كلينت": "pure_agent.client.OpenAIClient",
    "بور_اجينت_كلينت_افتح_AI_كلينت_ريكويست": "pure_agent.client.OpenAIClient.request",
    "بور_اجينت_كومون_ثريد_ساف_قائمة": "pure_agent.common.ThreadSafeList",
    "بور_اجينت_كومون_ثريد_ساف_قائمة_ألحق": "pure_agent.common.ThreadSafeList.append",
    "بور_اجينت_كومون_ثريد_ساف_قائمة_امسح": "pure_agent.common.ThreadSafeList.clear",
    "بور_اجينت_كومون_ثريد_ساف_قائمة_جلب_قائمة": "pure_agent.common.ThreadSafeList.get_list",
    "بور_اجينت_كومون_سجل_ليفيل": "pure_agent.common.LogLevel",
    "بور_اجينت_كومون_سينجليتون": "pure_agent.common.singleton",
    "بور_اجينت_كومون_ليت_قاموس": "pure_agent.common.LiteDict",
    "بور_اجينت_وتيلس_بريتي_برينت_نيستيد": "pure_agent.utils.pretty_print_nested",
    "بور_اجينت_وتيلس_كومبوت_فريد_هاش": "pure_agent.utils.compute_unique_hash",
}

PURE_AGENT_CONSTS = {
}

IMPORT_MODULES = ['pure_agent', 'pure_agent.agents', 'pure_agent.append_msgs', 'pure_agent.cache', 'pure_agent.client', 'pure_agent.common', 'pure_agent.tasks', 'pure_agent.tools', 'pure_agent.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pure_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURE_AGENT_HELP = [
    "# pure_agent - مكتبة pure_agent للغة APL",
]

_PURE_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pure_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURE_AGENT_CONSTS:
        return PURE_AGENT_CONSTS[word]
    if word in PURE_AGENT_FUNCS:
        return PURE_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURE_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURE_AGENT_TOKEN.sub(_pure_agent_replace, text)
