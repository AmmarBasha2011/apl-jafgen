Last updated: 2026-12-14

# مكتبة jafgen للغة APL

مكتبة jafgen للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `jafgen`.

## التثبيت

```
عمار مكتبة تحميل jafgen
```

أو من داخل مشروعك:

```apl
استورد jafgen
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `jafgen`، فلازم تكون متسطبة:

```
pip install jafgen
```

## الكلمات اللي بتضيفها

**104 عنصراً عربياً** (الدوال: 100، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جافجين_ستوريس_ستور_ستور` | `jafgen.stores.store.Store` | دالة |
| `جافجين_ستوريس_ستور_ستور_أيام_سينك_افتح` | `jafgen.stores.store.Store.days_since_open` | دالة |
| `جافجين_ستوريس_ستور_ستور_إلى_قاموس` | `jafgen.stores.store.Store.to_dict` | دالة |
| `جافجين_ستوريس_ستور_ستور_ب_بوي` | `jafgen.stores.store.Store.p_buy` | دالة |
| `جافجين_ستوريس_ستور_ستور_تكرار_دقائق_افتح` | `jafgen.stores.store.Store.iter_minutes_open` | دالة |
| `جافجين_ستوريس_ستور_ستور_دقائق_افتح` | `jafgen.stores.store.Store.minutes_open` | دالة |
| `جافجين_ستوريس_ستور_ستور_كلوسيس_عند` | `jafgen.stores.store.Store.closes_at` | دالة |
| `جافجين_ستوريس_ستور_ستور_هل_افتح` | `jafgen.stores.store.Store.is_open` | دالة |
| `جافجين_ستوريس_ستور_ستور_هل_افتح_عند` | `jafgen.stores.store.Store.is_open_at` | دالة |
| `جافجين_ستوريس_ستور_ستور_وبينس_عند` | `jafgen.stores.store.Store.opens_at` | دالة |
| `جافجين_ستوريس_ستوك_ستوك` | `jafgen.stores.stock.Stock` | دالة |
| `جافجين_ستوريس_ستوك_ستوك_إلى_قاموس` | `jafgen.stores.stock.Stock.to_dict` | دالة |
| `جافجين_ستوريس_ستوك_ستوك_حدّث` | `jafgen.stores.stock.Stock.update` | دالة |
| `جافجين_ستوريس_سوبلي_سوبلي` | `jafgen.stores.supply.Supply` | دالة |
| `جافجين_ستوريس_سوبلي_سوبلي_إلى_قاموس` | `jafgen.stores.supply.Supply.to_dict` | دالة |
| `جافجين_ستوريس_عنصر_عنصر` | `jafgen.stores.item.Item` | دالة |
| `جافجين_ستوريس_عنصر_عنصر_إلى_قاموس` | `jafgen.stores.item.Item.to_dict` | دالة |
| `جافجين_ستوريس_ماركيت_ماركيت` | `jafgen.stores.market.Market` | دالة |
| `جافجين_ستوريس_ماركيت_ماركيت_سيم_يوم` | `jafgen.stores.market.Market.sim_day` | دالة |
| `جافجين_ستوريس_ينفينتوري_ينفينتوري` | `jafgen.stores.inventory.Inventory` | دالة |
| `جافجين_ستوريس_ينفينتوري_ينفينتوري_إلى_قاموس` | `jafgen.stores.inventory.Inventory.to_dict` | دالة |
| `جافجين_ستوريس_ينفينتوري_ينفينتوري_جلب_درينك` | `jafgen.stores.inventory.Inventory.get_drink` | دالة |
| `جافجين_ستوريس_ينفينتوري_ينفينتوري_جلب_فود` | `jafgen.stores.inventory.Inventory.get_food` | دالة |
| `جافجين_ستوريس_ينفينتوري_ينفينتوري_حدّث` | `jafgen.stores.inventory.Inventory.update` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون` | `jafgen.simulation.HoursOfOperation` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون_تكرار_دقائق` | `jafgen.simulation.HoursOfOperation.iter_minutes` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون_دقائق_افتح` | `jafgen.simulation.HoursOfOperation.minutes_open` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون_كلوسيس_عند` | `jafgen.simulation.HoursOfOperation.closes_at` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون_هل_افتح` | `jafgen.simulation.HoursOfOperation.is_open` | دالة |
| `جافجين_سيمولاتيون_ساعات_من_وبيراتيون_وبينس_عند` | `jafgen.simulation.HoursOfOperation.opens_at` | دالة |
| `جافجين_سيمولاتيون_سيمولاتيون` | `jafgen.simulation.Simulation` | دالة |
| `جافجين_سيمولاتيون_سيمولاتيون_ساف_ريسولتس` | `jafgen.simulation.Simulation.save_results` | دالة |
| `جافجين_سيمولاتيون_سيمولاتيون_شغّل_سيمولاتيون` | `jafgen.simulation.Simulation.run_simulation` | دالة |
| `جافجين_كلي_شغّل` | `jafgen.cli.run` | دالة |
| `جافجين_كورفيس_انوال_كورف` | `jafgen.curves.AnnualCurve` | دالة |
| `جافجين_كورفيس_انوال_كورف_ترانسلات_دومين` | `jafgen.curves.AnnualCurve.TranslateDomain` | دالة |
| `جافجين_كورفيس_انوال_كورف_يكسبر` | `jafgen.curves.AnnualCurve.Expr` | دالة |
| `جافجين_كورفيس_جروث_كورف` | `jafgen.curves.GrowthCurve` | دالة |
| `جافجين_كورفيس_جروث_كورف_ترانسلات_دومين` | `jafgen.curves.GrowthCurve.TranslateDomain` | دالة |
| `جافجين_كورفيس_جروث_كورف_يكسبر` | `jafgen.curves.GrowthCurve.Expr` | دالة |
| `جافجين_كورفيس_كورف` | `jafgen.curves.Curve` | دالة |
| `جافجين_كورفيس_كورف_ترانسلات_دومين` | `jafgen.curves.Curve.TranslateDomain` | دالة |
| `جافجين_كورفيس_كورف_يفال` | `jafgen.curves.Curve.eval` | دالة |
| `جافجين_كورفيس_كورف_يكسبر` | `jafgen.curves.Curve.Expr` | دالة |
| `جافجين_كورفيس_ويكيند_كورف` | `jafgen.curves.WeekendCurve` | دالة |
| `جافجين_كورفيس_ويكيند_كورف_ترانسلات_دومين` | `jafgen.curves.WeekendCurve.TranslateDomain` | دالة |
| `جافجين_كورفيس_ويكيند_كورف_يكسبر` | `jafgen.curves.WeekendCurve.Expr` | دالة |
| `جافجين_كورفيس_يوم` | `jafgen.curves.Day` | دالة |
| `جافجين_كورفيس_يوم_جلب_يفيكت` | `jafgen.curves.Day.get_effect` | دالة |
| `جافجين_كورفيس_يوم_عند_دقيقة` | `jafgen.curves.Day.at_minute` | دالة |
| `جافجين_كوستوميرس_تويت_تويت` | `jafgen.customers.tweet.Tweet` | دالة |
| `جافجين_كوستوميرس_تويت_تويت_إلى_قاموس` | `jafgen.customers.tweet.Tweet.to_dict` | دالة |
| `جافجين_كوستوميرس_تويت_تويت_كونستروكت_تويت` | `jafgen.customers.tweet.Tweet.construct_tweet` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_برونتش_كرود` | `jafgen.customers.customers.BrunchCrowd` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_ب_بوي_بيرسونا` | `jafgen.customers.customers.BrunchCrowd.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_ب_تويت_بيرسونا` | `jafgen.customers.customers.BrunchCrowd.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_جلب_وردير_عناصر` | `jafgen.customers.customers.BrunchCrowd.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_برونتش_كرود_جلب_وردير_وقت` | `jafgen.customers.customers.BrunchCrowd.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ريموت_وركير` | `jafgen.customers.customers.RemoteWorker` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_ب_بوي_بيرسونا` | `jafgen.customers.customers.RemoteWorker.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_ب_تويت_بيرسونا` | `jafgen.customers.customers.RemoteWorker.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_جلب_وردير_عناصر` | `jafgen.customers.customers.RemoteWorker.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ريموت_وركير_جلب_وردير_وقت` | `jafgen.customers.customers.RemoteWorker.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ستودينت` | `jafgen.customers.customers.Student` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ستودينت_ب_بوي_بيرسونا` | `jafgen.customers.customers.Student.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ستودينت_ب_تويت_بيرسونا` | `jafgen.customers.customers.Student.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ستودينت_جلب_وردير_عناصر` | `jafgen.customers.customers.Student.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_ستودينت_جلب_وردير_وقت` | `jafgen.customers.customers.Student.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كاسوالس` | `jafgen.customers.customers.Casuals` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كاسوالس_ب_بوي_بيرسونا` | `jafgen.customers.customers.Casuals.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كاسوالس_ب_تويت_بيرسونا` | `jafgen.customers.customers.Casuals.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كاسوالس_جلب_وردير_عناصر` | `jafgen.customers.customers.Casuals.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كاسوالس_جلب_وردير_وقت` | `jafgen.customers.customers.Casuals.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير` | `jafgen.customers.customers.Customer` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_إلى_قاموس` | `jafgen.customers.customers.Customer.to_dict` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي` | `jafgen.customers.customers.Customer.p_buy` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي_بيرسونا` | `jafgen.customers.customers.Customer.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_بوي_سيسون` | `jafgen.customers.customers.Customer.p_buy_season` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_تويت` | `jafgen.customers.customers.Customer.p_tweet` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_ب_تويت_بيرسونا` | `jafgen.customers.customers.Customer.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_تويت` | `jafgen.customers.customers.Customer.get_tweet` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير` | `jafgen.customers.customers.Customer.get_order` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير_عناصر` | `jafgen.customers.customers.Customer.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_جلب_وردير_وقت` | `jafgen.customers.customers.Customer.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوستومير_سيم_يوم` | `jafgen.customers.customers.Customer.sim_day` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوموتير` | `jafgen.customers.customers.Commuter` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوموتير_ب_بوي_بيرسونا` | `jafgen.customers.customers.Commuter.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوموتير_ب_تويت_بيرسونا` | `jafgen.customers.customers.Commuter.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوموتير_جلب_وردير_عناصر` | `jafgen.customers.customers.Commuter.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_كوموتير_جلب_وردير_وقت` | `jafgen.customers.customers.Commuter.get_order_time` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_هيلث_نوت` | `jafgen.customers.customers.HealthNut` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_ب_بوي_بيرسونا` | `jafgen.customers.customers.HealthNut.p_buy_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_ب_تويت_بيرسونا` | `jafgen.customers.customers.HealthNut.p_tweet_persona` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_جلب_وردير_عناصر` | `jafgen.customers.customers.HealthNut.get_order_items` | دالة |
| `جافجين_كوستوميرس_كوستوميرس_هيلث_نوت_جلب_وردير_وقت` | `jafgen.customers.customers.HealthNut.get_order_time` | دالة |
| `جافجين_كوستوميرس_وردير_عنصر_وردير_عنصر` | `jafgen.customers.order_item.OrderItem` | دالة |
| `جافجين_كوستوميرس_وردير_عنصر_وردير_عنصر_إلى_قاموس` | `jafgen.customers.order_item.OrderItem.to_dict` | دالة |
| `جافجين_كوستوميرس_وردير_وردير` | `jafgen.customers.order.Order` | دالة |
| `جافجين_كوستوميرس_وردير_وردير_إلى_قاموس` | `jafgen.customers.order.Order.to_dict` | دالة |
| `جافجين_كوستوميرس_وردير_وردير_عناصر_إلى_قاموس` | `jafgen.customers.order.Order.items_to_dict` | دالة |
| `جافجين_سيمولاتيون_T_3PM` | `jafgen.simulation.T_3PM` | ثابت |
| `جافجين_سيمولاتيون_T_7AM` | `jafgen.simulation.T_7AM` | ثابت |
| `جافجين_سيمولاتيون_T_8AM` | `jafgen.simulation.T_8AM` | ثابت |
| `جافجين_سيمولاتيون_T_8PM` | `jafgen.simulation.T_8PM` | ثابت |
