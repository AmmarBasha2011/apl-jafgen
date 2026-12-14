"""مولّد تلقائياً — مكتبة jafgen لـ APL.

مكتبة jafgen للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jafgen، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAFGEN_FUNCS = {
    "جافجين_ستوريس_ستور_ستور": "jafgen.stores.store.Store",
    "جافجين_ستوريس_ستور_ستور_أيام_سينك_افتح": "jafgen.stores.store.Store.days_since_open",
    "جافجين_ستوريس_ستور_ستور_إلى_قاموس": "jafgen.stores.store.Store.to_dict",
    "جافجين_ستوريس_ستور_ستور_ب_بوي": "jafgen.stores.store.Store.p_buy",
    "جافجين_ستوريس_ستور_ستور_تكرار_دقائق_افتح": "jafgen.stores.store.Store.iter_minutes_open",
    "جافجين_ستوريس_ستور_ستور_دقائق_افتح": "jafgen.stores.store.Store.minutes_open",
    "جافجين_ستوريس_ستور_ستور_كلوسيس_عند": "jafgen.stores.store.Store.closes_at",
    "جافجين_ستوريس_ستور_ستور_هل_افتح": "jafgen.stores.store.Store.is_open",
    "جافجين_ستوريس_ستور_ستور_هل_افتح_عند": "jafgen.stores.store.Store.is_open_at",
    "جافجين_ستوريس_ستور_ستور_وبينس_عند": "jafgen.stores.store.Store.opens_at",
    "جافجين_ستوريس_ستوك_ستوك": "jafgen.stores.stock.Stock",
    "جافجين_ستوريس_ستوك_ستوك_إلى_قاموس": "jafgen.stores.stock.Stock.to_dict",
    "جافجين_ستوريس_ستوك_ستوك_حدّث": "jafgen.stores.stock.Stock.update",
    "جافجين_ستوريس_سوبلي_سوبلي": "jafgen.stores.supply.Supply",
    "جافجين_ستوريس_سوبلي_سوبلي_إلى_قاموس": "jafgen.stores.supply.Supply.to_dict",
    "جافجين_ستوريس_عنصر_عنصر": "jafgen.stores.item.Item",
    "جافجين_ستوريس_عنصر_عنصر_إلى_قاموس": "jafgen.stores.item.Item.to_dict",
    "جافجين_ستوريس_ماركيت_ماركيت": "jafgen.stores.market.Market",
    "جافجين_ستوريس_ماركيت_ماركيت_سيم_يوم": "jafgen.stores.market.Market.sim_day",
    "جافجين_ستوريس_ينفينتوري_ينفينتوري": "jafgen.stores.inventory.Inventory",
    "جافجين_ستوريس_ينفينتوري_ينفينتوري_إلى_قاموس": "jafgen.stores.inventory.Inventory.to_dict",
    "جافجين_ستوريس_ينفينتوري_ينفينتوري_جلب_درينك": "jafgen.stores.inventory.Inventory.get_drink",
    "جافجين_ستوريس_ينفينتوري_ينفينتوري_جلب_فود": "jafgen.stores.inventory.Inventory.get_food",
    "جافجين_ستوريس_ينفينتوري_ينفينتوري_حدّث": "jafgen.stores.inventory.Inventory.update",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون": "jafgen.simulation.HoursOfOperation",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون_تكرار_دقائق": "jafgen.simulation.HoursOfOperation.iter_minutes",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون_دقائق_افتح": "jafgen.simulation.HoursOfOperation.minutes_open",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون_كلوسيس_عند": "jafgen.simulation.HoursOfOperation.closes_at",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون_هل_افتح": "jafgen.simulation.HoursOfOperation.is_open",
    "جافجين_سيمولاتيون_ساعات_من_وبيراتيون_وبينس_عند": "jafgen.simulation.HoursOfOperation.opens_at",
    "جافجين_سيمولاتيون_سيمولاتيون": "jafgen.simulation.Simulation",
    "جافجين_سيمولاتيون_سيمولاتيون_ساف_ريسولتس": "jafgen.simulation.Simulation.save_results",
    "جافجين_سيمولاتيون_سيمولاتيون_شغّل_سيمولاتيون": "jafgen.simulation.Simulation.run_simulation",
    "جافجين_كلي_شغّل": "jafgen.cli.run",
    "جافجين_كورفيس_انوال_كورف": "jafgen.curves.AnnualCurve",
    "جافجين_كورفيس_انوال_كورف_ترانسلات_دومين": "jafgen.curves.AnnualCurve.TranslateDomain",
    "جافجين_كورفيس_انوال_كورف_يكسبر": "jafgen.curves.AnnualCurve.Expr",
    "جافجين_كورفيس_جروث_كورف": "jafgen.curves.GrowthCurve",
    "جافجين_كورفيس_جروث_كورف_ترانسلات_دومين": "jafgen.curves.GrowthCurve.TranslateDomain",
    "جافجين_كورفيس_جروث_كورف_يكسبر": "jafgen.curves.GrowthCurve.Expr",
    "جافجين_كورفيس_كورف": "jafgen.curves.Curve",
    "جافجين_كورفيس_كورف_ترانسلات_دومين": "jafgen.curves.Curve.TranslateDomain",
    "جافجين_كورفيس_كورف_يفال": "jafgen.curves.Curve.eval",
    "جافجين_كورفيس_كورف_يكسبر": "jafgen.curves.Curve.Expr",
    "جافجين_كورفيس_ويكيند_كورف": "jafgen.curves.WeekendCurve",
    "جافجين_كورفيس_ويكيند_كورف_ترانسلات_دومين": "jafgen.curves.WeekendCurve.TranslateDomain",
    "جافجين_كورفيس_ويكيند_كورف_يكسبر": "jafgen.curves.WeekendCurve.Expr",
    "جافجين_كورفيس_يوم": "jafgen.curves.Day",
    "جافجين_كورفيس_يوم_جلب_يفيكت": "jafgen.curves.Day.get_effect",
    "جافجين_كورفيس_يوم_عند_دقيقة": "jafgen.curves.Day.at_minute",
    "جافجين_كوستوميرس_تويت_تويت": "jafgen.customers.tweet.Tweet",
    "جافجين_كوستوميرس_تويت_تويت_إلى_قاموس": "jafgen.customers.tweet.Tweet.to_dict",
    "جافجين_كوستوميرس_تويت_تويت_كونستروكت_تويت": "jafgen.customers.tweet.Tweet.construct_tweet",
    "جافجين_كوستوميرس_كوستوميرس_برونتش_كرود": "jafgen.customers.customers.BrunchCrowd",
    "جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_ب_بوي_بيرسونا": "jafgen.customers.customers.BrunchCrowd.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_ب_تويت_بيرسونا": "jafgen.customers.customers.BrunchCrowd.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_جلب_وردير_عناصر": "jafgen.customers.customers.BrunchCrowd.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_جلب_وردير_وقت": "jafgen.customers.customers.BrunchCrowd.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_ريموت_وركير": "jafgen.customers.customers.RemoteWorker",
    "جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_ب_بوي_بيرسونا": "jafgen.customers.customers.RemoteWorker.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_ب_تويت_بيرسونا": "jafgen.customers.customers.RemoteWorker.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_جلب_وردير_عناصر": "jafgen.customers.customers.RemoteWorker.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_جلب_وردير_وقت": "jafgen.customers.customers.RemoteWorker.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_ستودينت": "jafgen.customers.customers.Student",
    "جافجين_كوستوميرس_كوستوميرس_ستودينت_ب_بوي_بيرسونا": "jafgen.customers.customers.Student.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_ستودينت_ب_تويت_بيرسونا": "jafgen.customers.customers.Student.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_ستودينت_جلب_وردير_عناصر": "jafgen.customers.customers.Student.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_ستودينت_جلب_وردير_وقت": "jafgen.customers.customers.Student.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_كاسوالس": "jafgen.customers.customers.Casuals",
    "جافجين_كوستوميرس_كوستوميرس_كاسوالس_ب_بوي_بيرسونا": "jafgen.customers.customers.Casuals.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_كاسوالس_ب_تويت_بيرسونا": "jafgen.customers.customers.Casuals.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_كاسوالس_جلب_وردير_عناصر": "jafgen.customers.customers.Casuals.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_كاسوالس_جلب_وردير_وقت": "jafgen.customers.customers.Casuals.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير": "jafgen.customers.customers.Customer",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_إلى_قاموس": "jafgen.customers.customers.Customer.to_dict",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي": "jafgen.customers.customers.Customer.p_buy",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي_بيرسونا": "jafgen.customers.customers.Customer.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي_سيسون": "jafgen.customers.customers.Customer.p_buy_season",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_تويت": "jafgen.customers.customers.Customer.p_tweet",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_تويت_بيرسونا": "jafgen.customers.customers.Customer.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_تويت": "jafgen.customers.customers.Customer.get_tweet",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير": "jafgen.customers.customers.Customer.get_order",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير_عناصر": "jafgen.customers.customers.Customer.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير_وقت": "jafgen.customers.customers.Customer.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_كوستومير_سيم_يوم": "jafgen.customers.customers.Customer.sim_day",
    "جافجين_كوستوميرس_كوستوميرس_كوموتير": "jafgen.customers.customers.Commuter",
    "جافجين_كوستوميرس_كوستوميرس_كوموتير_ب_بوي_بيرسونا": "jafgen.customers.customers.Commuter.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_كوموتير_ب_تويت_بيرسونا": "jafgen.customers.customers.Commuter.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_كوموتير_جلب_وردير_عناصر": "jafgen.customers.customers.Commuter.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_كوموتير_جلب_وردير_وقت": "jafgen.customers.customers.Commuter.get_order_time",
    "جافجين_كوستوميرس_كوستوميرس_هيلث_نوت": "jafgen.customers.customers.HealthNut",
    "جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_ب_بوي_بيرسونا": "jafgen.customers.customers.HealthNut.p_buy_persona",
    "جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_ب_تويت_بيرسونا": "jafgen.customers.customers.HealthNut.p_tweet_persona",
    "جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_جلب_وردير_عناصر": "jafgen.customers.customers.HealthNut.get_order_items",
    "جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_جلب_وردير_وقت": "jafgen.customers.customers.HealthNut.get_order_time",
    "جافجين_كوستوميرس_وردير_عنصر_وردير_عنصر": "jafgen.customers.order_item.OrderItem",
    "جافجين_كوستوميرس_وردير_عنصر_وردير_عنصر_إلى_قاموس": "jafgen.customers.order_item.OrderItem.to_dict",
    "جافجين_كوستوميرس_وردير_وردير": "jafgen.customers.order.Order",
    "جافجين_كوستوميرس_وردير_وردير_إلى_قاموس": "jafgen.customers.order.Order.to_dict",
    "جافجين_كوستوميرس_وردير_وردير_عناصر_إلى_قاموس": "jafgen.customers.order.Order.items_to_dict",
}

JAFGEN_CONSTS = {
    "جافجين_سيمولاتيون_T_3PM": "jafgen.simulation.T_3PM",
    "جافجين_سيمولاتيون_T_7AM": "jafgen.simulation.T_7AM",
    "جافجين_سيمولاتيون_T_8AM": "jafgen.simulation.T_8AM",
    "جافجين_سيمولاتيون_T_8PM": "jafgen.simulation.T_8PM",
}

IMPORT_MODULES = ['jafgen', 'jafgen.cli', 'jafgen.curves', 'jafgen.customers.customers', 'jafgen.customers.order', 'jafgen.customers.order_item', 'jafgen.customers.tweet', 'jafgen.simulation', 'jafgen.stores.inventory', 'jafgen.stores.item', 'jafgen.stores.market', 'jafgen.stores.stock', 'jafgen.stores.store', 'jafgen.stores.supply']
IMPORT_CHECK = r"(?<![\w.])(?:jafgen)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAFGEN_HELP = [
    "# jafgen - مكتبة jafgen للغة APL",
]

_JAFGEN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jafgen_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAFGEN_CONSTS:
        return JAFGEN_CONSTS[word]
    if word in JAFGEN_FUNCS:
        return JAFGEN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAFGEN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAFGEN_TOKEN.sub(_jafgen_replace, text)
