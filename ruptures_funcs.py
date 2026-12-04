"""مولّد تلقائياً — مكتبة ruptures لـ APL.

مكتبة ruptures للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ruptures، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RUPTURES_FUNCS = {
    "روبتوريس_أساس_أساس_كوست": "ruptures.base.BaseCost",
    "روبتوريس_أساس_أساس_كوست_خطأ": "ruptures.base.BaseCost.error",
    "روبتوريس_أساس_أساس_كوست_فيت": "ruptures.base.BaseCost.fit",
    "روبتوريس_أساس_أساس_كوست_مجموع_من_كوستس": "ruptures.base.BaseCost.sum_of_costs",
    "روبتوريس_أساس_أساس_يستيماتور": "ruptures.base.BaseEstimator",
    "روبتوريس_أساس_أساس_يستيماتور_بريديكت": "ruptures.base.BaseEstimator.predict",
    "روبتوريس_أساس_أساس_يستيماتور_فيت": "ruptures.base.BaseEstimator.fit",
    "روبتوريس_أساس_أساس_يستيماتور_فيت_بريديكت": "ruptures.base.BaseEstimator.fit_predict",
    "روبتوريس_ديتيكتيون_بوتوموب_بوتوم_وب": "ruptures.detection.bottomup.BottomUp",
    "روبتوريس_ديتيكتيون_بوتوموب_بوتوم_وب_بريديكت": "ruptures.detection.bottomup.BottomUp.predict",
    "روبتوريس_ديتيكتيون_بوتوموب_بوتوم_وب_فيت": "ruptures.detection.bottomup.BottomUp.fit",
    "روبتوريس_ديتيكتيون_بوتوموب_بوتوم_وب_فيت_بريديكت": "ruptures.detection.bottomup.BottomUp.fit_predict",
    "روبتوريس_ديتيكتيون_بوتوموب_بوتوم_وب_ميرج": "ruptures.detection.bottomup.BottomUp.merge",
    "روبتوريس_ديتيكتيون_بيلت_بيلت": "ruptures.detection.pelt.Pelt",
    "روبتوريس_ديتيكتيون_بيلت_بيلت_بريديكت": "ruptures.detection.pelt.Pelt.predict",
    "روبتوريس_ديتيكتيون_بيلت_بيلت_فيت": "ruptures.detection.pelt.Pelt.fit",
    "روبتوريس_ديتيكتيون_بيلت_بيلت_فيت_بريديكت": "ruptures.detection.pelt.Pelt.fit_predict",
    "روبتوريس_ديتيكتيون_بينسيج_بينسيج": "ruptures.detection.binseg.Binseg",
    "روبتوريس_ديتيكتيون_بينسيج_بينسيج_بريديكت": "ruptures.detection.binseg.Binseg.predict",
    "روبتوريس_ديتيكتيون_بينسيج_بينسيج_سينجل_بكب": "ruptures.detection.binseg.Binseg.single_bkp",
    "روبتوريس_ديتيكتيون_بينسيج_بينسيج_فيت": "ruptures.detection.binseg.Binseg.fit",
    "روبتوريس_ديتيكتيون_بينسيج_بينسيج_فيت_بريديكت": "ruptures.detection.binseg.Binseg.fit_predict",
    "روبتوريس_ديتيكتيون_دينب_دينب": "ruptures.detection.dynp.Dynp",
    "روبتوريس_ديتيكتيون_دينب_دينب_بريديكت": "ruptures.detection.dynp.Dynp.predict",
    "روبتوريس_ديتيكتيون_دينب_دينب_سيج": "ruptures.detection.dynp.Dynp.seg",
    "روبتوريس_ديتيكتيون_دينب_دينب_فيت": "ruptures.detection.dynp.Dynp.fit",
    "روبتوريس_ديتيكتيون_دينب_دينب_فيت_بريديكت": "ruptures.detection.dynp.Dynp.fit_predict",
    "روبتوريس_ديتيكتيون_كيرنيلكبد_كيرنيل_CPD": "ruptures.detection.kernelcpd.KernelCPD",
    "روبتوريس_ديتيكتيون_كيرنيلكبد_كيرنيل_CPD_بريديكت": "ruptures.detection.kernelcpd.KernelCPD.predict",
    "روبتوريس_ديتيكتيون_كيرنيلكبد_كيرنيل_CPD_فيت": "ruptures.detection.kernelcpd.KernelCPD.fit",
    "روبتوريس_ديتيكتيون_كيرنيلكبد_كيرنيل_CPD_فيت_بريديكت": "ruptures.detection.kernelcpd.KernelCPD.fit_predict",
    "روبتوريس_ديتيكتيون_نافذة_نافذة": "ruptures.detection.window.Window",
    "روبتوريس_ديتيكتيون_نافذة_نافذة_بريديكت": "ruptures.detection.window.Window.predict",
    "روبتوريس_ديتيكتيون_نافذة_نافذة_فيت": "ruptures.detection.window.Window.fit",
    "روبتوريس_ديتيكتيون_نافذة_نافذة_فيت_بريديكت": "ruptures.detection.window.Window.fit_predict",
    "روبتوريس_كوستس_فاكتوري_كوست_فاكتوري": "ruptures.costs.factory.cost_factory",
    "روبتوريس_كوستس_كوستاوتوريجريسيف_كوست_AR": "ruptures.costs.costautoregressive.CostAR",
    "روبتوريس_كوستس_كوستاوتوريجريسيف_كوست_AR_خطأ": "ruptures.costs.costautoregressive.CostAR.error",
    "روبتوريس_كوستس_كوستاوتوريجريسيف_كوست_AR_فيت": "ruptures.costs.costautoregressive.CostAR.fit",
    "روبتوريس_كوستس_كوسترانك_كوست_رانك": "ruptures.costs.costrank.CostRank",
    "روبتوريس_كوستس_كوسترانك_كوست_رانك_خطأ": "ruptures.costs.costrank.CostRank.error",
    "روبتوريس_كوستس_كوسترانك_كوست_رانك_فيت": "ruptures.costs.costrank.CostRank.fit",
    "روبتوريس_كوستس_كوستربف_كوست_ربف": "ruptures.costs.costrbf.CostRbf",
    "روبتوريس_كوستس_كوستربف_كوست_ربف_خطأ": "ruptures.costs.costrbf.CostRbf.error",
    "روبتوريس_كوستس_كوستربف_كوست_ربف_فيت": "ruptures.costs.costrbf.CostRbf.fit",
    "روبتوريس_كوستس_كوستكلينير_كوست_C_لينير": "ruptures.costs.costclinear.CostCLinear",
    "روبتوريس_كوستس_كوستكلينير_كوست_C_لينير_خطأ": "ruptures.costs.costclinear.CostCLinear.error",
    "روبتوريس_كوستس_كوستكلينير_كوست_C_لينير_فيت": "ruptures.costs.costclinear.CostCLinear.fit",
    "روبتوريس_كوستس_كوستكوسين_كوست_كوسين": "ruptures.costs.costcosine.CostCosine",
    "روبتوريس_كوستس_كوستكوسين_كوست_كوسين_خطأ": "ruptures.costs.costcosine.CostCosine.error",
    "روبتوريس_كوستس_كوستكوسين_كوست_كوسين_فيت": "ruptures.costs.costcosine.CostCosine.fit",
    "روبتوريس_كوستس_كوستل_1_كوست_L_1": "ruptures.costs.costl1.CostL1",
    "روبتوريس_كوستس_كوستل_1_كوست_L_1_خطأ": "ruptures.costs.costl1.CostL1.error",
    "روبتوريس_كوستس_كوستل_1_كوست_L_1_فيت": "ruptures.costs.costl1.CostL1.fit",
    "روبتوريس_كوستس_كوستل_2_كوست_L_2": "ruptures.costs.costl2.CostL2",
    "روبتوريس_كوستس_كوستل_2_كوست_L_2_خطأ": "ruptures.costs.costl2.CostL2.error",
    "روبتوريس_كوستس_كوستل_2_كوست_L_2_فيت": "ruptures.costs.costl2.CostL2.fit",
    "روبتوريس_كوستس_كوستلينير_كوست_لينير": "ruptures.costs.costlinear.CostLinear",
    "روبتوريس_كوستس_كوستلينير_كوست_لينير_خطأ": "ruptures.costs.costlinear.CostLinear.error",
    "روبتوريس_كوستس_كوستلينير_كوست_لينير_فيت": "ruptures.costs.costlinear.CostLinear.fit",
    "روبتوريس_كوستس_كوستمل_كوست_مل": "ruptures.costs.costml.CostMl",
    "روبتوريس_كوستس_كوستمل_كوست_مل_خطأ": "ruptures.costs.costml.CostMl.error",
    "روبتوريس_كوستس_كوستمل_كوست_مل_فيت": "ruptures.costs.costml.CostMl.fit",
    "روبتوريس_كوستس_كوستنورمال_كوست_نورمال": "ruptures.costs.costnormal.CostNormal",
    "روبتوريس_كوستس_كوستنورمال_كوست_نورمال_خطأ": "ruptures.costs.costnormal.CostNormal.error",
    "روبتوريس_كوستس_كوستنورمال_كوست_نورمال_فيت": "ruptures.costs.costnormal.CostNormal.fit",
    "روبتوريس_ميتريكس_بريسيسيونريكال_بريسيسيون_ريكال": "ruptures.metrics.precisionrecall.precision_recall",
    "روبتوريس_ميتريكس_تيميرور_مينتيم": "ruptures.metrics.timeerror.meantime",
    "روبتوريس_ميتريكس_سانيتي_تشيك_باد_بارتيتيونس": "ruptures.metrics.sanity_check.BadPartitions",
    "روبتوريس_ميتريكس_سانيتي_تشيك_سانيتي_تشيك": "ruptures.metrics.sanity_check.sanity_check",
    "روبتوريس_وتيلس_بنود_بنود": "ruptures.utils.bnode.Bnode",
    "روبتوريس_وتيلس_دراوبكبس_دراو_بكبس": "ruptures.utils.drawbkps.draw_bkps",
    "روبتوريس_وتيلس_وتيلس_بيرويس": "ruptures.utils.utils.pairwise",
    "روبتوريس_وتيلس_وتيلس_سانيتي_تشيك": "ruptures.utils.utils.sanity_check",
    "روبتوريس_وتيلس_وتيلس_فك_الضم": "ruptures.utils.utils.unzip",
    "روبتوريس_يكسيبتيونس_باد_سيجمينتاتيون_باراميتيرس": "ruptures.exceptions.BadSegmentationParameters",
    "روبتوريس_يكسيبتيونس_نوت_يناوغ_بوينتس": "ruptures.exceptions.NotEnoughPoints",
}

RUPTURES_CONSTS = {
    "روبتوريس_فيرسيون_TYPE_تشيكينج": "ruptures.version.TYPE_CHECKING",
}

IMPORT_MODULES = ['ruptures', 'ruptures.base', 'ruptures.costs.costautoregressive', 'ruptures.costs.costclinear', 'ruptures.costs.costcosine', 'ruptures.costs.costl1', 'ruptures.costs.costl2', 'ruptures.costs.costlinear', 'ruptures.costs.costml', 'ruptures.costs.costnormal', 'ruptures.costs.costrank', 'ruptures.costs.costrbf', 'ruptures.costs.factory', 'ruptures.datasets.pw_constant', 'ruptures.datasets.pw_linear', 'ruptures.datasets.pw_normal', 'ruptures.datasets.pw_wavy', 'ruptures.detection.binseg', 'ruptures.detection.bottomup', 'ruptures.detection.dynp', 'ruptures.detection.kernelcpd', 'ruptures.detection.pelt', 'ruptures.detection.window', 'ruptures.exceptions', 'ruptures.metrics.hamming', 'ruptures.metrics.hausdorff', 'ruptures.metrics.precisionrecall', 'ruptures.metrics.randindex', 'ruptures.metrics.sanity_check', 'ruptures.metrics.timeerror', 'ruptures.show.display', 'ruptures.utils.bnode', 'ruptures.utils.drawbkps', 'ruptures.utils.utils', 'ruptures.version']
IMPORT_CHECK = r"(?<![\w.])(?:ruptures)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RUPTURES_HELP = [
    "# ruptures - مكتبة ruptures للغة APL",
]

_RUPTURES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ruptures_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RUPTURES_CONSTS:
        return RUPTURES_CONSTS[word]
    if word in RUPTURES_FUNCS:
        return RUPTURES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RUPTURES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RUPTURES_TOKEN.sub(_ruptures_replace, text)
