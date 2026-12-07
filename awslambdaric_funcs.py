"""مولّد تلقائياً — مكتبة awslambdaric لـ APL.

مكتبة awslambdaric للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية awslambdaric، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AWSLAMBDARIC_FUNCS = {
    "اوسلامبداريك_بوتستراب_إنشاء_سجل_سينك": "awslambdaric.bootstrap.create_log_sink",
    "اوسلامبداريك_بوتستراب_إنشاء_لامبدا_كونتيكست": "awslambdaric.bootstrap.create_lambda_context",
    "اوسلامبداريك_بوتستراب_بارس_جسون_هيدير": "awslambdaric.bootstrap.parse_json_header",
    "اوسلامبداريك_بوتستراب_بويلد_فاولت_نتيجة": "awslambdaric.bootstrap.build_fault_result",
    "اوسلامبداريك_بوتستراب_حدّث_كسري_ينف_فاريابل": "awslambdaric.bootstrap.update_xray_env_variable",
    "اوسلامبداريك_بوتستراب_ريبلاك_سطر_يندينتاتيون": "awslambdaric.bootstrap.replace_line_indentation",
    "اوسلامبداريك_بوتستراب_ستاندارد_سجل_سينك": "awslambdaric.bootstrap.StandardLogSink",
    "اوسلامبداريك_بوتستراب_ستاندارد_سجل_سينك_سجل": "awslambdaric.bootstrap.StandardLogSink.log",
    "اوسلامبداريك_بوتستراب_ستاندارد_سجل_سينك_سجل_خطأ": "awslambdaric.bootstrap.StandardLogSink.log_error",
    "اوسلامبداريك_بوتستراب_سجل_خطأ": "awslambdaric.bootstrap.log_error",
    "اوسلامبداريك_بوتستراب_شغّل": "awslambdaric.bootstrap.run",
    "اوسلامبداريك_بوتستراب_عند_ينيت_كومبليت": "awslambdaric.bootstrap.on_init_complete",
    "اوسلامبداريك_بوتستراب_فراميد_تيليميتري_سجل_سينك": "awslambdaric.bootstrap.FramedTelemetryLogSink",
    "اوسلامبداريك_بوتستراب_فراميد_تيليميتري_سجل_سينك_سجل": "awslambdaric.bootstrap.FramedTelemetryLogSink.log",
    "اوسلامبداريك_بوتستراب_فراميد_تيليميتري_سجل_سينك_سجل_خطأ": "awslambdaric.bootstrap.FramedTelemetryLogSink.log_error",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_صفّي": "awslambdaric.bootstrap.LambdaLoggerFilter",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_صفّي_صفّي": "awslambdaric.bootstrap.LambdaLoggerFilter.filter",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_هاندلير": "awslambdaric.bootstrap.LambdaLoggerHandler",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_هاندلير_ويث_فرام_نوع": "awslambdaric.bootstrap.LambdaLoggerHandlerWithFrameType",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_هاندلير_ويث_فرام_نوع_يميت": "awslambdaric.bootstrap.LambdaLoggerHandlerWithFrameType.emit",
    "اوسلامبداريك_بوتستراب_لامبدا_لوجير_هاندلير_يميت": "awslambdaric.bootstrap.LambdaLoggerHandler.emit",
    "اوسلامبداريك_بوتستراب_ماك_خطأ": "awslambdaric.bootstrap.make_error",
    "اوسلامبداريك_بوتستراب_ماك_كسري_فاولت": "awslambdaric.bootstrap.make_xray_fault",
    "اوسلامبداريك_بوتستراب_هاندل_يفينت_ريكويست": "awslambdaric.bootstrap.handle_event_request",
    "اوسلامبداريك_بوتستراب_ونبوفيريد": "awslambdaric.bootstrap.Unbuffered",
    "اوسلامبداريك_بوتستراب_ونبوفيريد_اكتب": "awslambdaric.bootstrap.Unbuffered.write",
    "اوسلامبداريك_بوتستراب_ونبوفيريد_وريتيلينيس": "awslambdaric.bootstrap.Unbuffered.writelines",
    "اوسلامبداريك_بوتستراب_يكستراكت_تراسيباك": "awslambdaric.bootstrap.extract_traceback",
    "اوسلامبداريك_بوتستراب_ينيت_تسجيل": "awslambdaric.bootstrap.init_logging",
    "اوسلامبداريك_لامبدا_إعداد_لامبدا_إعداد_بروفيدير": "awslambdaric.lambda_config.LambdaConfigProvider",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء": "awslambdaric.lambda_runtime_exception.FaultException",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_جسون_فورماتير": "awslambdaric.lambda_runtime_log_utils.JsonFormatter",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_جسون_فورماتير_فورمات": "awslambdaric.lambda_runtime_log_utils.JsonFormatter.format",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_سجل_فورمات": "awslambdaric.lambda_runtime_log_utils.LogFormat",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_سجل_فورمات_فروم_نص": "awslambdaric.lambda_runtime_log_utils.LogFormat.from_str",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_استدعاء_رابيد": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.call_rapid",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_انتظار_التالي_ينفوكاتيون": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.wait_next_invocation",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_بوست_ينفوكاتيون_خطأ": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.post_invocation_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_بوست_ينفوكاتيون_نتيجة": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.post_invocation_result",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_بوست_ينيت_خطأ": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.post_init_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_ريبورت_ريستور_خطأ": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.report_restore_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_ريستور_التالي": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.restore_next",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_هاندل_استثناء": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.handle_exception",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_أساس_لامبدا_رونتيم_كلينت_هاندل_ينيت_خطأ": "awslambdaric.lambda_runtime_client.BaseLambdaRuntimeClient.handle_init_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_رونتيم_كلينت": "awslambdaric.lambda_runtime_client.LambdaRuntimeClient",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_رونتيم_كلينت_خطأ": "awslambdaric.lambda_runtime_client.LambdaRuntimeClientError",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_رونتيم_كلينت_هاندل_استثناء": "awslambdaric.lambda_runtime_client.LambdaRuntimeClient.handle_exception",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_رونتيم_كلينت_هاندل_ينيت_خطأ": "awslambdaric.lambda_runtime_client.LambdaRuntimeClient.handle_init_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_مولتي_كونكورينت_رونتيم_كلينت": "awslambdaric.lambda_runtime_client.LambdaMultiConcurrentRuntimeClient",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_مولتي_كونكورينت_رونتيم_كلينت_هاندل_استثناء": "awslambdaric.lambda_runtime_client.LambdaMultiConcurrentRuntimeClient.handle_exception",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_لامبدا_مولتي_كونكورينت_رونتيم_كلينت_هاندل_ينيت_خطأ": "awslambdaric.lambda_runtime_client.LambdaMultiConcurrentRuntimeClient.handle_init_error",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_ينفوكاتيون_ريكويست": "awslambdaric.lambda_runtime_client.InvocationRequest",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_إلى_جسون": "awslambdaric.lambda_runtime_marshaller.to_json",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_لامبدا_مارشالير": "awslambdaric.lambda_runtime_marshaller.LambdaMarshaller",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_لامبدا_مارشالير_مارشال_ريسبونس": "awslambdaric.lambda_runtime_marshaller.LambdaMarshaller.marshal_response",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_لامبدا_مارشالير_ونمارشال_ريكويست": "awslambdaric.lambda_runtime_marshaller.LambdaMarshaller.unmarshal_request",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_ينكودير": "awslambdaric.lambda_runtime_marshaller.Encoder",
    "اوسلامبداريك_لامبدا_رونتيم_مارشالير_ينكودير_افتراضي": "awslambdaric.lambda_runtime_marshaller.Encoder.default",
    "اوسلامبداريك_لامبدا_رونتيم_هوكس_رونير_شغّل_بعد_ريستور": "awslambdaric.lambda_runtime_hooks_runner.run_after_restore",
    "اوسلامبداريك_لامبدا_رونتيم_هوكس_رونير_شغّل_قبل_سنابشوت": "awslambdaric.lambda_runtime_hooks_runner.run_before_snapshot",
    "اوسلامبداريك_لامبدا_كونتيكست_ضبط_وبج_فروم_قاموس": "awslambdaric.lambda_context.set_obj_from_dict",
    "اوسلامبداريك_لامبدا_كونتيكست_كلينت": "awslambdaric.lambda_context.Client",
    "اوسلامبداريك_لامبدا_كونتيكست_كلينت_كونتيكست": "awslambdaric.lambda_context.ClientContext",
    "اوسلامبداريك_لامبدا_كونتيكست_كوجنيتو_يدينتيتي": "awslambdaric.lambda_context.CognitoIdentity",
    "اوسلامبداريك_لامبدا_كونتيكست_لامبدا_كونتيكست": "awslambdaric.lambda_context.LambdaContext",
    "اوسلامبداريك_لامبدا_كونتيكست_لامبدا_كونتيكست_جلب_ريمينينج_وقت_ين_ميليس": "awslambdaric.lambda_context.LambdaContext.get_remaining_time_in_millis",
    "اوسلامبداريك_لامبدا_كونتيكست_لامبدا_كونتيكست_سجل": "awslambdaric.lambda_context.LambdaContext.log",
    "اوسلامبداريك_لامبدا_كونتيكست_لامبدا_كونتيكست_و_3_ك": "awslambdaric.lambda_context.LambdaContext.w3c",
    "اوسلامبداريك_لامبدا_كونتيكست_ماك_وبج_فروم_قاموس": "awslambdaric.lambda_context.make_obj_from_dict",
    "اوسلامبداريك_لامبدا_ليتيرالس_جلب_لامبدا_بريفيو_رونتيم_وارنينج_ميساج": "awslambdaric.lambda_literals.get_lambda_preview_runtime_warning_message",
    "اوسلامبداريك_لامبدا_مولتي_كونكورينت_وتيلس_مولتي_كونكورينت_رونير": "awslambdaric.lambda_multi_concurrent_utils.MultiConcurrentRunner",
    "اوسلامبداريك_لامبدا_مولتي_كونكورينت_وتيلس_مولتي_كونكورينت_رونير_شغّل_سينجل": "awslambdaric.lambda_multi_concurrent_utils.MultiConcurrentRunner.run_single",
    "اوسلامبداريك_لامبدا_مولتي_كونكورينت_وتيلس_مولتي_كونكورينت_رونير_شغّل_كونكورينت": "awslambdaric.lambda_multi_concurrent_utils.MultiConcurrentRunner.run_concurrent",
}

AWSLAMBDARIC_CONSTS = {
    "اوسلامبداريك_بوتستراب_AWS_لامبدا_ينيتياليزاتيون_TYPE": "awslambdaric.bootstrap.AWS_LAMBDA_INITIALIZATION_TYPE",
    "اوسلامبداريك_بوتستراب_ERROR_LOG_IDENT": "awslambdaric.bootstrap.ERROR_LOG_IDENT",
    "اوسلامبداريك_بوتستراب_ERROR_LOG_LINE_تيرمينات": "awslambdaric.bootstrap.ERROR_LOG_LINE_TERMINATE",
    "اوسلامبداريك_بوتستراب_INIT_TYPE_SNAP_START": "awslambdaric.bootstrap.INIT_TYPE_SNAP_START",
    "اوسلامبداريك_لامبدا_إعداد_لامبدا_إعداد_بروفيدير_AWS_لامبدا_MAX_كونكورينسي": "awslambdaric.lambda_config.LambdaConfigProvider.AWS_LAMBDA_MAX_CONCURRENCY",
    "اوسلامبداريك_لامبدا_إعداد_لامبدا_إعداد_بروفيدير_AWS_لامبدا_رونتيم_API": "awslambdaric.lambda_config.LambdaConfigProvider.AWS_LAMBDA_RUNTIME_API",
    "اوسلامبداريك_لامبدا_إعداد_لامبدا_إعداد_بروفيدير_AWS_يكسيكوتيون_ENV": "awslambdaric.lambda_config.LambdaConfigProvider.AWS_EXECUTION_ENV",
    "اوسلامبداريك_لامبدا_إعداد_لامبدا_إعداد_بروفيدير_سوكيت_PATH_ENV": "awslambdaric.lambda_config.LambdaConfigProvider.SOCKET_PATH_ENV",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_AFTER_ريستور_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.AFTER_RESTORE_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_BUILT_IN_مودول_كونفليكت": "awslambdaric.lambda_runtime_exception.FaultException.BUILT_IN_MODULE_CONFLICT",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_USER_CODE_سينتاكس_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.USER_CODE_SYNTAX_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_قبل_سنابشوت_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.BEFORE_SNAPSHOT_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_لامبدا_رونتيم_كلينت_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.LAMBDA_RUNTIME_CLIENT_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_لامبدا_كونتيكست_ونمارشال_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.LAMBDA_CONTEXT_UNMARSHAL_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_مارشال_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.MARSHAL_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_مالفورميد_هاندلير_NAME": "awslambdaric.lambda_runtime_exception.FaultException.MALFORMED_HANDLER_NAME",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_هاندلير_NOT_FOUND": "awslambdaric.lambda_runtime_exception.FaultException.HANDLER_NOT_FOUND",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_ونمارشال_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.UNMARSHAL_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_استثناء_فاولت_استثناء_يمبورت_مودول_ERROR": "awslambdaric.lambda_runtime_exception.FaultException.IMPORT_MODULE_ERROR",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_سجل_فورمات_JSON": "awslambdaric.lambda_runtime_log_utils.LogFormat.JSON",
    "اوسلامبداريك_لامبدا_رونتيم_سجل_وتيلس_سجل_فورمات_TEXT": "awslambdaric.lambda_runtime_log_utils.LogFormat.TEXT",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_ERROR_TYPE_هيدير": "awslambdaric.lambda_runtime_client.ERROR_TYPE_HEADER",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_افتراضي_RETRY_MAX_محاولات": "awslambdaric.lambda_runtime_client.DEFAULT_RETRY_MAX_ATTEMPTS",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_افتراضي_RETRY_باكوف_عامل": "awslambdaric.lambda_runtime_client.DEFAULT_RETRY_BACKOFF_FACTOR",
    "اوسلامبداريك_لامبدا_رونتيم_كلينت_افتراضي_RETRY_ينيتيال_DELAY": "awslambdaric.lambda_runtime_client.DEFAULT_RETRY_INITIAL_DELAY",
    "اوسلامبداريك_لامبدا_مولتي_كونكورينت_وتيلس_وركير_POOL_ينيتياليزينج_EVENT": "awslambdaric.lambda_multi_concurrent_utils.WORKER_POOL_INITIALIZING_EVENT",
}

IMPORT_MODULES = ['awslambdaric', 'awslambdaric.bootstrap', 'awslambdaric.lambda_config', 'awslambdaric.lambda_context', 'awslambdaric.lambda_literals', 'awslambdaric.lambda_multi_concurrent_utils', 'awslambdaric.lambda_runtime_client', 'awslambdaric.lambda_runtime_exception', 'awslambdaric.lambda_runtime_hooks_runner', 'awslambdaric.lambda_runtime_log_utils', 'awslambdaric.lambda_runtime_marshaller']
IMPORT_CHECK = r"(?<![\w.])(?:awslambdaric)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AWSLAMBDARIC_HELP = [
    "# awslambdaric - مكتبة awslambdaric للغة APL",
]

_AWSLAMBDARIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _awslambdaric_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AWSLAMBDARIC_CONSTS:
        return AWSLAMBDARIC_CONSTS[word]
    if word in AWSLAMBDARIC_FUNCS:
        return AWSLAMBDARIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AWSLAMBDARIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AWSLAMBDARIC_TOKEN.sub(_awslambdaric_replace, text)
