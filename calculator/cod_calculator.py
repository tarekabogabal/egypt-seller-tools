#!/usr/bin/env python3
"""حاسبة رفض الاستلام للبائع المصري.

بتحسب:
- تكلفة الطلب المرفوض الواحد (شحن + مرتجع + تغليف + إعلان).
- الربح المتوقع من كل طلب بعد نسبة الرفض.
- أقل سعر بيع يحقق ربحًا مستهدفًا بعد نسبة الرفض.

التشغيل: python3 cod_calculator.py
"""


def refused_order_cost(shipping, return_shipping, packaging, ad_cost):
    """تكلفة طلب واحد اترفض عند الاستلام."""
    return shipping + return_shipping + packaging + ad_cost


def expected_profit_per_order(price, product_cost, shipping, return_shipping,
                              packaging, ad_cost, refusal_rate):
    """الربح المتوقع من كل طلب، مع حساب نسبة الرفض.

    refusal_rate: نسبة الرفض كرقم عشري، مثال 0.25 يعني 25%.
    الشحن بيتحصل من العميل عند الاستلام، فمش بيتحسب تكلفة
    في الطلب المستلم، لكنه خسارة كاملة في الطلب المرفوض.
    """
    if not 0 <= refusal_rate < 1:
        raise ValueError("نسبة الرفض لازم تكون بين 0 وأقل من 1")
    accepted_profit = price - product_cost - packaging - ad_cost
    refused_loss = refused_order_cost(shipping, return_shipping,
                                      packaging, ad_cost)
    return (1 - refusal_rate) * accepted_profit - refusal_rate * refused_loss


def minimum_price(product_cost, shipping, return_shipping, packaging,
                  ad_cost, refusal_rate, target_profit):
    """أقل سعر بيع يحقق الربح المستهدف من كل طلب بعد نسبة الرفض."""
    if not 0 <= refusal_rate < 1:
        raise ValueError("نسبة الرفض لازم تكون بين 0 وأقل من 1")
    refused_loss = refused_order_cost(shipping, return_shipping,
                                      packaging, ad_cost)
    # target = (1-r)*(price - cost - packaging - ad) - r*refused_loss
    return (target_profit + refusal_rate * refused_loss) / (1 - refusal_rate) \
        + product_cost + packaging + ad_cost


def ask(prompt):
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("اكتب رقم صحيح من فضلك.")


def main():
    print("حاسبة رفض الاستلام — كل الأرقام بالجنيه")
    price = ask("سعر بيع المنتج: ")
    product_cost = ask("تكلفة المنتج عليك: ")
    shipping = ask("مصاريف الشحن للطلب: ")
    return_shipping = ask("مصاريف المرتجع لو اترفض: ")
    packaging = ask("تكلفة التغليف: ")
    ad_cost = ask("تكلفة الإعلان لكل طلب: ")
    refusal_percent = ask("نسبة رفض الاستلام عندك (%): ")
    target_profit = ask("الربح اللي عايزه من كل طلب: ")

    rate = refusal_percent / 100
    refused = refused_order_cost(shipping, return_shipping, packaging, ad_cost)
    expected = expected_profit_per_order(
        price, product_cost, shipping, return_shipping,
        packaging, ad_cost, rate)
    min_price = minimum_price(
        product_cost, shipping, return_shipping, packaging,
        ad_cost, rate, target_profit)

    print()
    print(f"الطلب المرفوض الواحد بيكلفك: {refused:.2f} جنيه")
    print(f"الربح المتوقع من كل طلب بسعرك الحالي: {expected:.2f} جنيه")
    print(f"أقل سعر بيع يحقق ربح {target_profit:.2f} جنيه بعد الرفض: "
          f"{min_price:.2f} جنيه")
    if expected < 0:
        print("تنبيه: بسعرك الحالي ونسبة الرفض دي انت بتخسر من كل طلب.")


if __name__ == "__main__":
    main()
