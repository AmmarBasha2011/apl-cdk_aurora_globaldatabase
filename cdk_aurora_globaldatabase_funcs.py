"""مولّد تلقائياً — مكتبة cdk_aurora_globaldatabase لـ APL.

مكتبة cdk_aurora_globaldatabase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdk_aurora_globaldatabase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDK_AURORA_GLOBALDATABASE_FUNCS = {
    "كدك_اورورا_جلوبالداتاباس_جلوبال_اورورا_RDS_سلاف_ينفرا": "cdk_aurora_globaldatabase.GlobalAuroraRDSSlaveInfra",
    "كدك_اورورا_جلوبالداتاباس_جلوبال_اورورا_RDS_سلاف_ينفرا_بروبس": "cdk_aurora_globaldatabase.GlobalAuroraRDSSlaveInfraProps",
    "كدك_اورورا_جلوبالداتاباس_جلوبال_اورورا_RDS_ماستير": "cdk_aurora_globaldatabase.GlobalAuroraRDSMaster",
    "كدك_اورورا_جلوبالداتاباس_جلوبال_اورورا_RDS_ماستير_أضف_ريجيونال_كلوستير": "cdk_aurora_globaldatabase.GlobalAuroraRDSMaster.add_regional_cluster",
    "كدك_اورورا_جلوبالداتاباس_جلوبال_اورورا_RDS_ماستير_بروبس": "cdk_aurora_globaldatabase.GlobalAuroraRDSMasterProps",
    "كدك_اورورا_جلوبالداتاباس_ريجيونال_خيارات": "cdk_aurora_globaldatabase.RegionalOptions",
    "كدك_اورورا_جلوبالداتاباس_ستاك_بارامس": "cdk_aurora_globaldatabase.StackParams",
    "كدك_اورورا_جلوبالداتاباس_مي_SQ_لتيم_زون": "cdk_aurora_globaldatabase.MySQLtimeZone",
    "كدك_اورورا_جلوبالداتاباس_ينستانك_نوع_ينوم": "cdk_aurora_globaldatabase.InstanceTypeEnum",
}

CDK_AURORA_GLOBALDATABASE_CONSTS = {
}

IMPORT_MODULES = ['cdk_aurora_globaldatabase']
IMPORT_CHECK = r"(?<![\w.])(?:cdk_aurora_globaldatabase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDK_AURORA_GLOBALDATABASE_HELP = [
    "# cdk_aurora_globaldatabase - مكتبة cdk_aurora_globaldatabase للغة APL",
]

_CDK_AURORA_GLOBALDATABASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdk_aurora_globaldatabase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDK_AURORA_GLOBALDATABASE_CONSTS:
        return CDK_AURORA_GLOBALDATABASE_CONSTS[word]
    if word in CDK_AURORA_GLOBALDATABASE_FUNCS:
        return CDK_AURORA_GLOBALDATABASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDK_AURORA_GLOBALDATABASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDK_AURORA_GLOBALDATABASE_TOKEN.sub(_cdk_aurora_globaldatabase_replace, text)
