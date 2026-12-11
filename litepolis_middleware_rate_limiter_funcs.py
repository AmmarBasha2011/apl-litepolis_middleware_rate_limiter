"""مولّد تلقائياً — مكتبة litepolis_middleware_rate_limiter لـ APL.

مكتبة litepolis_middleware_rate_limiter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية litepolis_middleware_rate_limiter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LITEPOLIS_MIDDLEWARE_RATE_LIMITER_FUNCS = {
    "ليتيبوليس_ميدليوار_معدل_ليميتير_كور_أضف_ميدليوار": "litepolis_middleware_rate_limiter.core.add_middleware",
    "ليتيبوليس_ميدليوار_معدل_ليميتير_كور_معدل_ليميتير_ميدليوار": "litepolis_middleware_rate_limiter.core.RateLimiterMiddleware",
    "ليتيبوليس_ميدليوار_معدل_ليميتير_كور_معدل_ليميتير_ميدليوار_ديسباتش": "litepolis_middleware_rate_limiter.core.RateLimiterMiddleware.dispatch",
    "ليتيبوليس_ميدليوار_معدل_ليميتير_وتيلس_توكين_بوكيت": "litepolis_middleware_rate_limiter.utils.TokenBucket",
    "ليتيبوليس_ميدليوار_معدل_ليميتير_وتيلس_توكين_بوكيت_أضف_توكينس": "litepolis_middleware_rate_limiter.utils.TokenBucket.add_tokens",
    "ليتيبوليس_ميدليوار_معدل_ليميتير_وتيلس_توكين_بوكيت_خذ_توكين": "litepolis_middleware_rate_limiter.utils.TokenBucket.take_token",
}

LITEPOLIS_MIDDLEWARE_RATE_LIMITER_CONSTS = {
}

IMPORT_MODULES = ['litepolis_middleware_rate_limiter', 'litepolis_middleware_rate_limiter.core', 'litepolis_middleware_rate_limiter.utils']
IMPORT_CHECK = r"(?<![\w.])(?:litepolis_middleware_rate_limiter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LITEPOLIS_MIDDLEWARE_RATE_LIMITER_HELP = [
    "# litepolis_middleware_rate_limiter - مكتبة litepolis_middleware_rate_limiter للغة APL",
]

_LITEPOLIS_MIDDLEWARE_RATE_LIMITER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _litepolis_middleware_rate_limiter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LITEPOLIS_MIDDLEWARE_RATE_LIMITER_CONSTS:
        return LITEPOLIS_MIDDLEWARE_RATE_LIMITER_CONSTS[word]
    if word in LITEPOLIS_MIDDLEWARE_RATE_LIMITER_FUNCS:
        return LITEPOLIS_MIDDLEWARE_RATE_LIMITER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LITEPOLIS_MIDDLEWARE_RATE_LIMITER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LITEPOLIS_MIDDLEWARE_RATE_LIMITER_TOKEN.sub(_litepolis_middleware_rate_limiter_replace, text)
