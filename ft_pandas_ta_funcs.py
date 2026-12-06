"""مولّد تلقائياً — مكتبة ft_pandas_ta لـ APL.

مكتبة pandas_ta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pandas_ta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FT_PANDAS_TA_FUNCS = {
    "بانداس_تا_كور_أساس_بانداس_وبجيكت": "pandas_ta.core.BasePandasObject",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس": "pandas_ta.core.AnalysisIndicators",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ابو": "pandas_ta.core.AnalysisIndicators.apo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ابوف": "pandas_ta.core.AnalysisIndicators.above",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ابوف_قيمة": "pandas_ta.core.AnalysisIndicators.above_value",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ابيراتيون": "pandas_ta.core.AnalysisIndicators.aberration",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_اتر": "pandas_ta.core.AnalysisIndicators.atr",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_اد": "pandas_ta.core.AnalysisIndicators.ad",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ادكس": "pandas_ta.core.AnalysisIndicators.adx",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ادوسك": "pandas_ta.core.AnalysisIndicators.adosc",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ارون": "pandas_ta.core.AnalysisIndicators.aroon",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_اكباندس": "pandas_ta.core.AnalysisIndicators.accbands",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_الما": "pandas_ta.core.AnalysisIndicators.alma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_امات": "pandas_ta.core.AnalysisIndicators.amat",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_انحياز": "pandas_ta.core.AnalysisIndicators.bias",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_او": "pandas_ta.core.AnalysisIndicators.ao",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_اوبف": "pandas_ta.core.AnalysisIndicators.aobv",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_باندس": "pandas_ta.core.AnalysisIndicators.bbands",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بجو": "pandas_ta.core.AnalysisIndicators.pgo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بديست": "pandas_ta.core.AnalysisIndicators.pdist",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_برار": "pandas_ta.core.AnalysisIndicators.brar",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بسار": "pandas_ta.core.AnalysisIndicators.psar",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بسل": "pandas_ta.core.AnalysisIndicators.psl",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بفت": "pandas_ta.core.AnalysisIndicators.pvt",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بفر": "pandas_ta.core.AnalysisIndicators.pvr",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بفو": "pandas_ta.core.AnalysisIndicators.pvo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بفول": "pandas_ta.core.AnalysisIndicators.pvol",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بفي": "pandas_ta.core.AnalysisIndicators.pvi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بو": "pandas_ta.core.AnalysisIndicators.ppo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بوب": "pandas_ta.core.AnalysisIndicators.bop",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بوما": "pandas_ta.core.AnalysisIndicators.pwma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بيرسينت_ريتورن": "pandas_ta.core.AnalysisIndicators.percent_return",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بيلو": "pandas_ta.core.AnalysisIndicators.below",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_بيلو_قيمة": "pandas_ta.core.AnalysisIndicators.below_value",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ت_3": "pandas_ta.core.AnalysisIndicators.t3",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تد_تسلسل": "pandas_ta.core.AnalysisIndicators.td_seq",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تريكس": "pandas_ta.core.AnalysisIndicators.trix",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تريما": "pandas_ta.core.AnalysisIndicators.trima",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تسي": "pandas_ta.core.AnalysisIndicators.tsi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تسيجنالس": "pandas_ta.core.AnalysisIndicators.tsignals",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تشوب": "pandas_ta.core.AnalysisIndicators.chop",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تم_تريند": "pandas_ta.core.AnalysisIndicators.ttm_trend",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_توس_ستديفال": "pandas_ta.core.AnalysisIndicators.tos_stdevall",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تيكير": "pandas_ta.core.AnalysisIndicators.ticker",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_تيما": "pandas_ta.core.AnalysisIndicators.tema",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ثيرمو": "pandas_ta.core.AnalysisIndicators.thermo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_جما": "pandas_ta.core.AnalysisIndicators.jma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_دبو": "pandas_ta.core.AnalysisIndicators.dpo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_دم": "pandas_ta.core.AnalysisIndicators.dm",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_دونتشيان": "pandas_ta.core.AnalysisIndicators.donchian",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ديكريسينج": "pandas_ta.core.AnalysisIndicators.decreasing",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ديكي": "pandas_ta.core.AnalysisIndicators.decay",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ديما": "pandas_ta.core.AnalysisIndicators.dema",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_رسكس": "pandas_ta.core.AnalysisIndicators.rsx",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_رسي": "pandas_ta.core.AnalysisIndicators.rsi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_رفجي": "pandas_ta.core.AnalysisIndicators.rvgi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_رفي": "pandas_ta.core.AnalysisIndicators.rvi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_رما": "pandas_ta.core.AnalysisIndicators.rma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_روك": "pandas_ta.core.AnalysisIndicators.roc",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_زسكور": "pandas_ta.core.AnalysisIndicators.zscore",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_زلما": "pandas_ta.core.AnalysisIndicators.zlma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ستديف": "pandas_ta.core.AnalysisIndicators.stdev",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ستراتيجي": "pandas_ta.core.AnalysisIndicators.strategy",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ستك": "pandas_ta.core.AnalysisIndicators.stc",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ستوتش": "pandas_ta.core.AnalysisIndicators.stoch",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ستوتشرسي": "pandas_ta.core.AnalysisIndicators.stochrsi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سجل_ريتورن": "pandas_ta.core.AnalysisIndicators.log_return",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سف": "pandas_ta.core.AnalysisIndicators.ssf",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سكويز": "pandas_ta.core.AnalysisIndicators.squeeze",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سكويز_برو": "pandas_ta.core.AnalysisIndicators.squeeze_pro",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سكيو": "pandas_ta.core.AnalysisIndicators.skew",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سلوب": "pandas_ta.core.AnalysisIndicators.slope",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سما": "pandas_ta.core.AnalysisIndicators.sma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سمي": "pandas_ta.core.AnalysisIndicators.smi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سوبيرتريند": "pandas_ta.core.AnalysisIndicators.supertrend",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سوما": "pandas_ta.core.AnalysisIndicators.swma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_سينوما": "pandas_ta.core.AnalysisIndicators.sinwma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_شورت_شغّل": "pandas_ta.core.AnalysisIndicators.short_run",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_صحيح_مدى": "pandas_ta.core.AnalysisIndicators.true_range",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فاريانك": "pandas_ta.core.AnalysisIndicators.variance",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فب": "pandas_ta.core.AnalysisIndicators.vp",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فهف": "pandas_ta.core.AnalysisIndicators.vhf",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فواب": "pandas_ta.core.AnalysisIndicators.vwap",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فورتيكس": "pandas_ta.core.AnalysisIndicators.vortex",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فوما": "pandas_ta.core.AnalysisIndicators.fwma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فوما_2": "pandas_ta.core.AnalysisIndicators.vwma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فيديا": "pandas_ta.core.AnalysisIndicators.vidya",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_فيشير": "pandas_ta.core.AnalysisIndicators.fisher",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ق": "pandas_ta.core.AnalysisIndicators.qqe",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_قستيك": "pandas_ta.core.AnalysisIndicators.qstick",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ك": "pandas_ta.core.AnalysisIndicators.kc",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كاما": "pandas_ta.core.AnalysisIndicators.kama",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كتي": "pandas_ta.core.AnalysisIndicators.cti",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كج": "pandas_ta.core.AnalysisIndicators.cg",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كدج": "pandas_ta.core.AnalysisIndicators.kdj",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كدل_باتيرن": "pandas_ta.core.AnalysisIndicators.cdl_pattern",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كدل_ز": "pandas_ta.core.AnalysisIndicators.cdl_z",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كروس": "pandas_ta.core.AnalysisIndicators.cross",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كروس_قيمة": "pandas_ta.core.AnalysisIndicators.cross_value",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كسب": "pandas_ta.core.AnalysisIndicators.cksp",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كست": "pandas_ta.core.AnalysisIndicators.kst",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كسي": "pandas_ta.core.AnalysisIndicators.cci",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كسيجنالس": "pandas_ta.core.AnalysisIndicators.xsignals",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كفو": "pandas_ta.core.AnalysisIndicators.cfo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كفو_2": "pandas_ta.core.AnalysisIndicators.kvo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كمف": "pandas_ta.core.AnalysisIndicators.cmf",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كمو": "pandas_ta.core.AnalysisIndicators.cmo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كوانتيل": "pandas_ta.core.AnalysisIndicators.quantile",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كوبوك": "pandas_ta.core.AnalysisIndicators.coppock",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كورتوسيس": "pandas_ta.core.AnalysisIndicators.kurtosis",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_كونستانتس": "pandas_ta.core.AnalysisIndicators.constants",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_لونج_شغّل": "pandas_ta.core.AnalysisIndicators.long_run",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_لينريج": "pandas_ta.core.AnalysisIndicators.linreg",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ماد": "pandas_ta.core.AnalysisIndicators.mad",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ماسي": "pandas_ta.core.AnalysisIndicators.massi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ماكد": "pandas_ta.core.AnalysisIndicators.macd",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_مفي": "pandas_ta.core.AnalysisIndicators.mfi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_مكجد": "pandas_ta.core.AnalysisIndicators.mcgd",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_موم": "pandas_ta.core.AnalysisIndicators.mom",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ميدبريك": "pandas_ta.core.AnalysisIndicators.midprice",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ميدبوينت": "pandas_ta.core.AnalysisIndicators.midpoint",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ناتر": "pandas_ta.core.AnalysisIndicators.natr",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_نفي": "pandas_ta.core.AnalysisIndicators.nvi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ها": "pandas_ta.core.AnalysisIndicators.ha",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هل_2": "pandas_ta.core.AnalysisIndicators.hl2",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هلك_3": "pandas_ta.core.AnalysisIndicators.hlc3",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هما": "pandas_ta.core.AnalysisIndicators.hma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هوك": "pandas_ta.core.AnalysisIndicators.hwc",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هوما": "pandas_ta.core.AnalysisIndicators.hwma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_هيلو": "pandas_ta.core.AnalysisIndicators.hilo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_و": "pandas_ta.core.AnalysisIndicators.uo",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وبف": "pandas_ta.core.AnalysisIndicators.obv",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وسيط": "pandas_ta.core.AnalysisIndicators.median",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وكب": "pandas_ta.core.AnalysisIndicators.wcp",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وما": "pandas_ta.core.AnalysisIndicators.wma",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وهلك_4": "pandas_ta.core.AnalysisIndicators.ohlc4",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_وي": "pandas_ta.core.AnalysisIndicators.ui",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ويلر": "pandas_ta.core.AnalysisIndicators.willr",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يبسو": "pandas_ta.core.AnalysisIndicators.ebsw",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يتشيموكو": "pandas_ta.core.AnalysisIndicators.ichimoku",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ير": "pandas_ta.core.AnalysisIndicators.er",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يري": "pandas_ta.core.AnalysisIndicators.eri",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يفي": "pandas_ta.core.AnalysisIndicators.efi",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يما": "pandas_ta.core.AnalysisIndicators.ema",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ينتروبي": "pandas_ta.core.AnalysisIndicators.entropy",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ينديكاتورس": "pandas_ta.core.AnalysisIndicators.indicators",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ينكريسينج": "pandas_ta.core.AnalysisIndicators.increasing",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_ينيرتيا": "pandas_ta.core.AnalysisIndicators.inertia",
    "بانداس_تا_كور_اناليسيس_ينديكاتورس_يوم": "pandas_ta.core.AnalysisIndicators.eom",
    "بانداس_تا_كور_ستراتيجي": "pandas_ta.core.Strategy",
    "بانداس_تا_كور_ستراتيجي_إجمالي_تا": "pandas_ta.core.Strategy.total_ta",
    "بانداس_تا_كوستوم_إنشاء_دير": "pandas_ta.custom.create_dir",
    "بانداس_تا_كوستوم_بيند": "pandas_ta.custom.bind",
    "بانداس_تا_كوستوم_جلب_مودول_فونكتيونس": "pandas_ta.custom.get_module_functions",
    "بانداس_تا_كوستوم_حمّل_ينديكاتور_مودول": "pandas_ta.custom.load_indicator_module",
    "بانداس_تا_كوستوم_يمبورت_دير": "pandas_ta.custom.import_dir",
    "بانداس_تا_ما_ما": "pandas_ta.ma.ma",
    "بانداس_تا_وتيلس_بيانات_الفافانتاج_اف": "pandas_ta.utils.data.alphavantage.av",
    "بانداس_تا_وتيلس_بيانات_ياهوفينانك_يف": "pandas_ta.utils.data.yahoofinance.yf",
}

FT_PANDAS_TA_CONSTS = {
}

IMPORT_MODULES = ['pandas_ta', 'pandas_ta.candles.cdl_doji', 'pandas_ta.candles.cdl_inside', 'pandas_ta.candles.cdl_pattern', 'pandas_ta.candles.cdl_z', 'pandas_ta.candles.ha', 'pandas_ta.core', 'pandas_ta.custom', 'pandas_ta.cycles.ebsw', 'pandas_ta.ma', 'pandas_ta.momentum.ao', 'pandas_ta.momentum.apo', 'pandas_ta.momentum.bias', 'pandas_ta.momentum.bop', 'pandas_ta.momentum.brar', 'pandas_ta.momentum.cci', 'pandas_ta.momentum.cfo', 'pandas_ta.momentum.cg', 'pandas_ta.momentum.cmo', 'pandas_ta.momentum.coppock', 'pandas_ta.momentum.cti', 'pandas_ta.momentum.dm', 'pandas_ta.momentum.er', 'pandas_ta.momentum.eri', 'pandas_ta.momentum.fisher', 'pandas_ta.momentum.inertia', 'pandas_ta.momentum.kdj', 'pandas_ta.momentum.kst', 'pandas_ta.momentum.macd', 'pandas_ta.momentum.mom', 'pandas_ta.momentum.pgo', 'pandas_ta.momentum.ppo', 'pandas_ta.momentum.psl', 'pandas_ta.momentum.pvo', 'pandas_ta.momentum.qqe', 'pandas_ta.momentum.roc', 'pandas_ta.momentum.rsi', 'pandas_ta.momentum.rsx', 'pandas_ta.momentum.rvgi', 'pandas_ta.momentum.slope', 'pandas_ta.momentum.smi', 'pandas_ta.momentum.squeeze', 'pandas_ta.momentum.squeeze_pro', 'pandas_ta.momentum.stc', 'pandas_ta.momentum.stoch', 'pandas_ta.momentum.stochrsi', 'pandas_ta.momentum.td_seq', 'pandas_ta.momentum.trix', 'pandas_ta.momentum.tsi', 'pandas_ta.momentum.uo', 'pandas_ta.momentum.willr', 'pandas_ta.overlap.alma', 'pandas_ta.overlap.dema', 'pandas_ta.overlap.ema', 'pandas_ta.overlap.fwma', 'pandas_ta.overlap.hilo', 'pandas_ta.overlap.hl2', 'pandas_ta.overlap.hlc3', 'pandas_ta.overlap.hma', 'pandas_ta.overlap.hwma', 'pandas_ta.overlap.ichimoku', 'pandas_ta.overlap.jma', 'pandas_ta.overlap.kama', 'pandas_ta.overlap.linreg', 'pandas_ta.overlap.ma', 'pandas_ta.overlap.mcgd', 'pandas_ta.overlap.midpoint', 'pandas_ta.overlap.midprice', 'pandas_ta.overlap.ohlc4', 'pandas_ta.overlap.pwma', 'pandas_ta.overlap.rma', 'pandas_ta.overlap.sinwma', 'pandas_ta.overlap.sma', 'pandas_ta.overlap.ssf', 'pandas_ta.overlap.supertrend', 'pandas_ta.overlap.swma', 'pandas_ta.overlap.t3', 'pandas_ta.overlap.tema', 'pandas_ta.overlap.trima', 'pandas_ta.overlap.vidya', 'pandas_ta.overlap.vwap', 'pandas_ta.overlap.vwma', 'pandas_ta.overlap.wcp', 'pandas_ta.overlap.wma', 'pandas_ta.overlap.zlma', 'pandas_ta.performance.drawdown', 'pandas_ta.performance.log_return', 'pandas_ta.performance.percent_return', 'pandas_ta.statistics.entropy', 'pandas_ta.statistics.kurtosis', 'pandas_ta.statistics.mad', 'pandas_ta.statistics.median', 'pandas_ta.statistics.quantile', 'pandas_ta.statistics.skew', 'pandas_ta.statistics.stdev', 'pandas_ta.statistics.tos_stdevall', 'pandas_ta.statistics.variance', 'pandas_ta.statistics.zscore', 'pandas_ta.trend.adx', 'pandas_ta.trend.amat', 'pandas_ta.trend.aroon', 'pandas_ta.trend.chop', 'pandas_ta.trend.cksp', 'pandas_ta.trend.decay', 'pandas_ta.trend.decreasing', 'pandas_ta.trend.dpo', 'pandas_ta.trend.increasing', 'pandas_ta.trend.long_run', 'pandas_ta.trend.psar', 'pandas_ta.trend.qstick', 'pandas_ta.trend.short_run', 'pandas_ta.trend.tsignals', 'pandas_ta.trend.ttm_trend', 'pandas_ta.trend.vhf', 'pandas_ta.trend.vortex', 'pandas_ta.trend.xsignals', 'pandas_ta.utils.data.alphavantage', 'pandas_ta.utils.data.yahoofinance', 'pandas_ta.volatility.aberration', 'pandas_ta.volatility.accbands', 'pandas_ta.volatility.atr', 'pandas_ta.volatility.bbands', 'pandas_ta.volatility.donchian', 'pandas_ta.volatility.hwc', 'pandas_ta.volatility.kc', 'pandas_ta.volatility.massi', 'pandas_ta.volatility.natr', 'pandas_ta.volatility.pdist', 'pandas_ta.volatility.rvi', 'pandas_ta.volatility.thermo', 'pandas_ta.volatility.true_range', 'pandas_ta.volatility.ui', 'pandas_ta.volume.ad', 'pandas_ta.volume.adosc', 'pandas_ta.volume.aobv', 'pandas_ta.volume.cmf', 'pandas_ta.volume.efi', 'pandas_ta.volume.eom', 'pandas_ta.volume.kvo', 'pandas_ta.volume.mfi', 'pandas_ta.volume.nvi', 'pandas_ta.volume.obv', 'pandas_ta.volume.pvi', 'pandas_ta.volume.pvol', 'pandas_ta.volume.pvr', 'pandas_ta.volume.pvt', 'pandas_ta.volume.vp']
IMPORT_CHECK = r"(?<![\w.])(?:pandas_ta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FT_PANDAS_TA_HELP = [
    "# ft_pandas_ta - مكتبة pandas_ta للغة APL",
]

_FT_PANDAS_TA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ft_pandas_ta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FT_PANDAS_TA_CONSTS:
        return FT_PANDAS_TA_CONSTS[word]
    if word in FT_PANDAS_TA_FUNCS:
        return FT_PANDAS_TA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FT_PANDAS_TA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FT_PANDAS_TA_TOKEN.sub(_ft_pandas_ta_replace, text)
