"""مولّد تلقائياً — مكتبة paytmchecksum لـ APL.

مكتبة paytmchecksum للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية paytmchecksum، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAYTMCHECKSUM_FUNCS = {
    "بيتمتشيكسوم_بيتم_تشيكسوم_جلب_نص_حسب_بارامس": "paytmchecksum.PaytmChecksum.getStringByParams",
    "بيتمتشيكسوم_بيتم_تشيكسوم_جينيرات_سيجناتور": "paytmchecksum.PaytmChecksum.generateSignature",
    "بيتمتشيكسوم_بيتم_تشيكسوم_جينيرات_سيجناتور_حسب_نص": "paytmchecksum.PaytmChecksum.generateSignatureByString",
    "بيتمتشيكسوم_بيتم_تشيكسوم_جينيرات_عشوائي_نص": "paytmchecksum.PaytmChecksum.generateRandomString",
    "بيتمتشيكسوم_بيتم_تشيكسوم_ديكريبت": "paytmchecksum.PaytmChecksum.decrypt",
    "بيتمتشيكسوم_بيتم_تشيكسوم_فيريفي_سيجناتور": "paytmchecksum.PaytmChecksum.verifySignature",
    "بيتمتشيكسوم_بيتم_تشيكسوم_فيريفي_سيجناتور_حسب_نص": "paytmchecksum.PaytmChecksum.verifySignatureByString",
    "بيتمتشيكسوم_بيتم_تشيكسوم_كالكولات_تشيكسوم": "paytmchecksum.PaytmChecksum.calculateChecksum",
    "بيتمتشيكسوم_بيتم_تشيكسوم_كالكولات_هاش": "paytmchecksum.PaytmChecksum.calculateHash",
    "بيتمتشيكسوم_بيتم_تشيكسوم_ينكريبت": "paytmchecksum.PaytmChecksum.encrypt",
}

PAYTMCHECKSUM_CONSTS = {
    "بيتمتشيكسوم_بيتم_تشيكسوم_BLOCK_SIZE": "paytmchecksum.PaytmChecksum.BLOCK_SIZE",
}

IMPORT_MODULES = ['paytmchecksum', 'paytmchecksum.PaytmChecksum']
IMPORT_CHECK = r"(?<![\w.])(?:paytmchecksum)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAYTMCHECKSUM_HELP = [
    "# paytmchecksum - مكتبة paytmchecksum للغة APL",
]

_PAYTMCHECKSUM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _paytmchecksum_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAYTMCHECKSUM_CONSTS:
        return PAYTMCHECKSUM_CONSTS[word]
    if word in PAYTMCHECKSUM_FUNCS:
        return PAYTMCHECKSUM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAYTMCHECKSUM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAYTMCHECKSUM_TOKEN.sub(_paytmchecksum_replace, text)
