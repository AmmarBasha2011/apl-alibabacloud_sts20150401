"""مولّد تلقائياً — مكتبة alibabacloud_sts20150401 لـ APL.

مكتبة alibabacloud_sts20150401 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_sts20150401، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_STS20150401_FUNCS = {
    "علي_بابا_اس_تي_اس_كلينت_كلينت": "alibabacloud_sts20150401.client.Client",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول": "alibabacloud_sts20150401.client.Client.assume_role",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_خيارات": "alibabacloud_sts20150401.client.Client.assume_role_with_options",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_خيارات_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_with_options_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_سامل": "alibabacloud_sts20150401.client.Client.assume_role_with_saml",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_سامل_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_with_saml_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ساملويث_خيارات": "alibabacloud_sts20150401.client.Client.assume_role_with_samlwith_options",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ساملويث_خيارات_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_with_samlwith_options_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ويدك": "alibabacloud_sts20150401.client.Client.assume_role_with_oidc",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ويدك_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_with_oidc_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ويدكويث_خيارات": "alibabacloud_sts20150401.client.Client.assume_role_with_oidcwith_options",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_اسوم_رول_ويث_ويدكويث_خيارات_اسينك": "alibabacloud_sts20150401.client.Client.assume_role_with_oidcwith_options_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_جلب_كالير_يدينتيتي": "alibabacloud_sts20150401.client.Client.get_caller_identity",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_جلب_كالير_يدينتيتي_اسينك": "alibabacloud_sts20150401.client.Client.get_caller_identity_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_جلب_كالير_يدينتيتي_ويث_خيارات": "alibabacloud_sts20150401.client.Client.get_caller_identity_with_options",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_جلب_كالير_يدينتيتي_ويث_خيارات_اسينك": "alibabacloud_sts20150401.client.Client.get_caller_identity_with_options_async",
    "علي_بابا_اس_تي_اس_كلينت_كلينت_جلب_يندبوينت": "alibabacloud_sts20150401.client.Client.get_endpoint",
}

ALIBABACLOUD_STS20150401_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_sts20150401', 'alibabacloud_sts20150401.client']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_sts20150401)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_STS20150401_HELP = [
    "# alibabacloud_sts20150401 - مكتبة alibabacloud_sts20150401 للغة APL",
]

_ALIBABACLOUD_STS20150401_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_sts20150401_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_STS20150401_CONSTS:
        return ALIBABACLOUD_STS20150401_CONSTS[word]
    if word in ALIBABACLOUD_STS20150401_FUNCS:
        return ALIBABACLOUD_STS20150401_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_STS20150401_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_STS20150401_TOKEN.sub(_alibabacloud_sts20150401_replace, text)
