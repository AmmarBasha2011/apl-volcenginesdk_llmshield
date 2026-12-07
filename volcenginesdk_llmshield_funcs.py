"""مولّد تلقائياً — مكتبة volcenginesdk_llmshield لـ APL.

مكتبة volcenginesdkllmshield للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية volcenginesdkllmshield، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VOLCENGINESDK_LLMSHIELD_FUNCS = {
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بلوك_ديتيل_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.BlockDetailV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بوسيتيون_معلومات": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PositionInfo",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بيرميت_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PermitV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بيرميت_V_2_كونفيرت_بيرميت_مطابقات_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PermitV2.convert_permit_matches_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بيرميت_طابق_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PermitMatchV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بيرميت_معلومات_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PermitInfoV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_بيرميت_معلومات_V_2_كونفيرت_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.PermitInfoV2.convert_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_تول_استدعاء": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ToolCall",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_جينيرات_تدفق_V_2_ريسبونس": "volcenginesdkllmshield.api.llm_shield_sdk_v2.GenerateStreamV2Response",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_جينيرات_تدفق_V_2_ريسبونس_بيانات": "volcenginesdkllmshield.api.llm_shield_sdk_v2.GenerateStreamV2ResponseData",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_جينيرات_تدفق_V_2_ريكويست": "volcenginesdkllmshield.api.llm_shield_sdk_v2.GenerateStreamV2Request",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_جينيرات_تدفق_نتيجة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.GenerateStreamResult",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_جينيرات_سوماريز_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.GenerateSummarizeV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_خطأ_معلومات": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ErrorInfo",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_V_2_كونفيرت_هيت_ستراتيجيس_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionV2.convert_hit_strategies_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_ديتيل_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionDetailV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريبلاك_ديتيل_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ReplaceDetailV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسبونس_ميتاداتا": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ResponseMetadata",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_V_2_كونفيرت_ريسك_مطابقات_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskV2.convert_risk_matches_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_V_2_كونفيرت_ساورك_ينفوس_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskV2.convert_source_infos_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_طابق_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskMatchV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_معلومات_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskInfoV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ريسك_معلومات_V_2_كونفيرت_لاشيء_إلى_قائمة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.RiskInfoV2.convert_none_to_list",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ساورك_معلومات_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.SourceInfoV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_سيسيون_مهلة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.SessionTimeout",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_سيسيون_مهلة_ريكويست": "volcenginesdkllmshield.api.llm_shield_sdk_v2.SessionTimeout.request",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_طابق_ساورك": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MatchSource",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_فونكتيون_استدعاء": "volcenginesdkllmshield.api.llm_shield_sdk_v2.FunctionCall",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_جينيرات_V_2_تدفق": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.GenerateV2Stream",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ديكريبت_ريسبونس": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.DecryptResponse",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ضبط_بروكسي": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.SetProxy",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ضبط_كون_أقصى": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.SetConnMax",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ضبط_يك_ينيت": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.SetAiccInit",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_موديرات": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.Moderate",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_موديرات_تدفق": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.ModerateStream",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_موديرات_تدفق_اسينك": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.ModerateStreamAsync",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ينكريبت": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.Encrypt",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كلينت_V_2_ينكريبت_ويث_ريسبونس": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ClientV2.EncryptWithResponse",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كوستوم_JSON_ينكودير": "volcenginesdkllmshield.api.llm_shield_sdk_v2.CustomJSONEncoder",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كوستوم_JSON_ينكودير_افتراضي": "volcenginesdkllmshield.api.llm_shield_sdk_v2.CustomJSONEncoder.default",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_اسينك_تدفق_سيسيون": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2AsyncStreamSession",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون_هل_ادفانسيد_نمط_ينابليد": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession.is_advanced_mode_enabled",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون_هل_نيد_سيند": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession.is_need_send",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون_وس_ثابت_سيند_نافذة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession.use_fixed_send_window",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون_وس_نيل_عند_نوت_سيند": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession.use_nil_on_not_send",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_تدفق_سيسيون_وس_ينكريمينتال_ريتورن": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2StreamSession.use_incremental_return",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_ريسبونس": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2Response",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_ريكويست": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2Request",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_موديرات_V_2_نتيجة": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ModerateV2Result",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_مولتي_جزء": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MultiPart",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ميساج_V_2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MessageV2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_وسير_اكتيون": "volcenginesdkllmshield.api.llm_shield_sdk_v2.UserAction",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يماج_بوسيتيون_معلومات": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ImagePositionInfo",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_جلب_سيرفيك_كود": "volcenginesdkllmshield.models.llm_shield_sign.GetServiceCode",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_ريكويست_سيجن": "volcenginesdkllmshield.models.llm_shield_sign.request_sign",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_ضبط_سيرفيك_ديف": "volcenginesdkllmshield.models.llm_shield_sign.SetServiceDev",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_نورم_كويري": "volcenginesdkllmshield.models.llm_shield_sign.norm_query",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_هاش_شا_256": "volcenginesdkllmshield.models.llm_shield_sign.hash_sha256",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_هماك_شا_256": "volcenginesdkllmshield.models.llm_shield_sign.hmac_sha256",
    "فولسينجينيسدكلمشيلد_موديلس_لم_شيلد_سيجن_وتك_نو": "volcenginesdkllmshield.models.llm_shield_sign.utc_now",
}

VOLCENGINESDK_LLMSHIELD_CONSTS = {
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_LLM_تدفق_SEND_BASE_نافذة_V2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.LLM_STREAM_SEND_BASE_WINDOW_V2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_LLM_تدفق_SEND_يكسبونينت_V2": "volcenginesdkllmshield.api.llm_shield_sdk_v2.LLM_STREAM_SEND_EXPONENT_V2",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_خيار_LOG_LEVEL": "volcenginesdkllmshield.api.llm_shield_sdk_v2.OPTION_LOG_LEVEL",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_خيار_ريوريت_URL": "volcenginesdkllmshield.api.llm_shield_sdk_v2.OPTION_REWRITE_URL",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_خيار_ينابل_AICC": "volcenginesdkllmshield.api.llm_shield_sdk_v2.OPTION_ENABLE_AICC",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2_BLOCK": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2.BLOCK",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2_MARK": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2.MARK",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2_PASS": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2.PASS",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2_ريبلاك": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2.REPLACE",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_ديسيسيون_نوع_V_2_وبتيميز": "volcenginesdkllmshield.api.llm_shield_sdk_v2.DecisionTypeV2.OPTIMIZE",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_طابق_ساورك_ADMIN_كونتينتليب": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MatchSource.ADMIN_CONTENTLIB",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_طابق_ساورك_USER_كونتينتليب": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MatchSource.USER_CONTENTLIB",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_طابق_ساورك_جلوبال_كونتينتليب": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MatchSource.GLOBAL_CONTENTLIB",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_طابق_ساورك_ونكنون": "volcenginesdkllmshield.api.llm_shield_sdk_v2.MatchSource.UNKNOWN",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2_AUDIO": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2.AUDIO",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2_FILE": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2.FILE",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2_IMAGE": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2.IMAGE",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2_TEXT": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2.TEXT",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_كونتينت_نوع_V_2_VIDEO": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ContentTypeV2.VIDEO",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_وسير_اكتيون_BLOCK": "volcenginesdkllmshield.api.llm_shield_sdk_v2.UserAction.BLOCK",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_وسير_اكتيون_MARK": "volcenginesdkllmshield.api.llm_shield_sdk_v2.UserAction.MARK",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_وسير_اكتيون_PASS": "volcenginesdkllmshield.api.llm_shield_sdk_v2.UserAction.PASS",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_وسير_اكتيون_ريبلاك": "volcenginesdkllmshield.api.llm_shield_sdk_v2.UserAction.REPLACE",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_HOOK_NAME": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.HOOK_NAME",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_RUN_ID": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.RUN_ID",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_TRACE_ID": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.TRACE_ID",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_USER_ID": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.USER_ID",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_سيسيون_ID": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.SESSION_ID",
    "فولسينجينيسدكلمشيلد_ابي_لم_شيلد_سدك_ف_2_يكستينسيونس_مفتاح_كونتيكست_ID": "volcenginesdkllmshield.api.llm_shield_sdk_v2.ExtensionsKey.CONTEXT_ID",
    "فولسينجينيسدكلمشيلد_خيار_LOG_LEVEL": "volcenginesdkllmshield.OPTION_LOG_LEVEL",
    "فولسينجينيسدكلمشيلد_خيار_ريوريت_URL": "volcenginesdkllmshield.OPTION_REWRITE_URL",
    "فولسينجينيسدكلمشيلد_خيار_ينابل_AICC": "volcenginesdkllmshield.OPTION_ENABLE_AICC",
}

IMPORT_MODULES = ['volcenginesdkllmshield', 'volcenginesdkllmshield.api.llm_shield_sdk_v2', 'volcenginesdkllmshield.models.llm_shield_sign']
IMPORT_CHECK = r"(?<![\w.])(?:volcenginesdkllmshield)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VOLCENGINESDK_LLMSHIELD_HELP = [
    "# volcenginesdk_llmshield - مكتبة volcenginesdkllmshield للغة APL",
]

_VOLCENGINESDK_LLMSHIELD_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _volcenginesdk_llmshield_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VOLCENGINESDK_LLMSHIELD_CONSTS:
        return VOLCENGINESDK_LLMSHIELD_CONSTS[word]
    if word in VOLCENGINESDK_LLMSHIELD_FUNCS:
        return VOLCENGINESDK_LLMSHIELD_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VOLCENGINESDK_LLMSHIELD_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VOLCENGINESDK_LLMSHIELD_TOKEN.sub(_volcenginesdk_llmshield_replace, text)
