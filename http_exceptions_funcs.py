"""مولّد تلقائياً — مكتبة http_exceptions لـ APL.

مكتبة http_exceptions للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية http_exceptions، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTP_EXCEPTIONS_FUNCS = {
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_HTTP_فيرسيون_نوت_سوبورتيد_استثناء": "http_exceptions.server_exceptions.HTTPVersionNotSupportedException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_باد_جاتيوي_استثناء": "http_exceptions.server_exceptions.BadGatewayException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_جاتيوي_مهلة_استثناء": "http_exceptions.server_exceptions.GatewayTimeoutException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_سيرفير_استثناء": "http_exceptions.server_exceptions.ServerException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_سيرفيك_ونافيلابل_استثناء": "http_exceptions.server_exceptions.ServiceUnavailableException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_فاريانت_السو_نيجوتياتيس_استثناء": "http_exceptions.server_exceptions.VariantAlsoNegotiatesException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_لوب_ديتيكتيد_استثناء": "http_exceptions.server_exceptions.LoopDetectedException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_نوت_يكستينديد_استثناء": "http_exceptions.server_exceptions.NotExtendedException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_نوت_يمبليمينتيد_استثناء": "http_exceptions.server_exceptions.NotImplementedException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_نيتورك_اوثينتيكاتيون_ريكويريد_استثناء": "http_exceptions.server_exceptions.NetworkAuthenticationRequiredException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_ينتيرنال_سيرفير_خطأ_استثناء": "http_exceptions.server_exceptions.InternalServerErrorException",
    "هتب_يكسيبتيونس_سيرفير_يكسيبتيونس_ينسوفيسينت_ستوراج_استثناء": "http_exceptions.server_exceptions.InsufficientStorageException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_URI_تو_لونج_استثناء": "http_exceptions.client_exceptions.URITooLongException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_باد_ريكويست_استثناء": "http_exceptions.client_exceptions.BadRequestException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_بروكسي_اوثينتيكاتيون_ريكويريد_استثناء": "http_exceptions.client_exceptions.ProxyAuthenticationRequiredException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_بريكونديتيون_ريكويريد_استثناء": "http_exceptions.client_exceptions.PreconditionRequiredException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_بريكونديتيون_فيليد_استثناء": "http_exceptions.client_exceptions.PreconditionFailedException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_بيلود_تو_لارج_استثناء": "http_exceptions.client_exceptions.PayloadTooLargeException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_بيمينت_ريكويريد_استثناء": "http_exceptions.client_exceptions.PaymentRequiredException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_تو_كثير_ريكويستس_استثناء": "http_exceptions.client_exceptions.TooManyRequestsException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_تو_يرلي_استثناء": "http_exceptions.client_exceptions.TooEarlyException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_جون_استثناء": "http_exceptions.client_exceptions.GoneException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ريكويست_مهلة_استثناء": "http_exceptions.client_exceptions.RequestTimeoutException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ريكويست_هيدير_فيلدس_تو_لارج_استثناء": "http_exceptions.client_exceptions.RequestHeaderFieldsTooLargeException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_طول_ريكويريد_استثناء": "http_exceptions.client_exceptions.LengthRequiredException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_فوربيدين_استثناء": "http_exceptions.client_exceptions.ForbiddenException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_فيليد_ديبيندينسي_استثناء": "http_exceptions.client_exceptions.FailedDependencyException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_كلينت_استثناء": "http_exceptions.client_exceptions.ClientException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_كونفليكت_استثناء": "http_exceptions.client_exceptions.ConflictException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_لوكيد_استثناء": "http_exceptions.client_exceptions.LockedException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_مدى_نوت_ساتيسفيابل_استثناء": "http_exceptions.client_exceptions.RangeNotSatisfiableException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ميثود_نوت_الويد_استثناء": "http_exceptions.client_exceptions.MethodNotAllowedException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ميسديريكتيد_ريكويست_استثناء": "http_exceptions.client_exceptions.MisdirectedRequestException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_نو_ريسبونس_استثناء": "http_exceptions.client_exceptions.NoResponseException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_نوت_اكسيبتابل_استثناء": "http_exceptions.client_exceptions.NotAcceptableException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_نوت_فاوند_استثناء": "http_exceptions.client_exceptions.NotFoundException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_وبجراد_ريكويريد_استثناء": "http_exceptions.client_exceptions.UpgradeRequiredException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ونافيلابل_فور_ليجال_ريسونس_استثناء": "http_exceptions.client_exceptions.UnavailableForLegalReasonsException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_وناوثوريزيد_استثناء": "http_exceptions.client_exceptions.UnauthorizedException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ونبروسيسابل_ينتيتي_استثناء": "http_exceptions.client_exceptions.UnprocessableEntityException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_ونسوبورتيد_ميديا_نوع_استثناء": "http_exceptions.client_exceptions.UnsupportedMediaTypeException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_يكسبيكتاتيون_فيليد_استثناء": "http_exceptions.client_exceptions.ExpectationFailedException",
    "هتب_يكسيبتيونس_كلينت_يكسيبتيونس_يم_A_تيبوت_استثناء": "http_exceptions.client_exceptions.ImATeapotException",
    "هتب_يكسيبتيونس_هتب_استثناء_HTTP_استثناء": "http_exceptions.http_exception.HTTPException",
    "هتب_يكسيبتيونس_هتب_استثناء_HTTP_استثناء_فروم_ستاتوس_كود": "http_exceptions.http_exception.HTTPException.from_status_code",
}

HTTP_EXCEPTIONS_CONSTS = {
}

IMPORT_MODULES = ['http_exceptions', 'http_exceptions.client_exceptions', 'http_exceptions.http_exception', 'http_exceptions.server_exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:http_exceptions)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTP_EXCEPTIONS_HELP = [
    "# http_exceptions - مكتبة http_exceptions للغة APL",
]

_HTTP_EXCEPTIONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _http_exceptions_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTP_EXCEPTIONS_CONSTS:
        return HTTP_EXCEPTIONS_CONSTS[word]
    if word in HTTP_EXCEPTIONS_FUNCS:
        return HTTP_EXCEPTIONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTP_EXCEPTIONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTP_EXCEPTIONS_TOKEN.sub(_http_exceptions_replace, text)
