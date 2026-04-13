"""
Unit Economics Calculator for DTC E-Commerce
Calculates break-even CPA, gross margin, and net profit.
"""


def calculate_unit_economics(
    selling_price: float,
    cogs: float,
    shipping_cost: float = 0.0,
    ad_spend_per_click: float = 0.27,
    conversion_rate: float = 0.01
) -> dict:
    """
    Calculate break-even and profitability metrics.

    Args:
        selling_price: What the customer pays (e.g. 49.99)
        cogs: Cost of goods from supplier (e.g. 22.00)
        shipping_cost: Cost to ship to customer (0 if free shipping)
        ad_spend_per_click: Facebook/Google CPC (e.g. 0.20)
        conversion_rate: Decimal CVR (e.g. 0.01 = 1%)

    Returns:
        dict with margin, break-even CPA, clicks to first sale, verdict
    """
    gross_margin = selling_price - cogs - shipping_cost
    break_even_cpa = gross_margin  # Max you can spend per sale and break even
    clicks_to_sale = int(1 / conversion_rate)
    spend_to_sale = round(ad_spend_per_click * clicks_to_sale, 2)
    net_profit = gross_margin - spend_to_sale

    if net_profit > 0:
        verdict = f"PROFITABLE — ${net_profit:.2f} net profit per sale"
    elif net_profit == 0:
        verdict = "BREAK EVEN — No profit, no loss"
    else:
        verdict = f"UNPROFITABLE — Losing ${abs(net_profit):.2f} per sale"

    return {
        "selling_price": selling_price,
        "cogs": cogs,
        "gross_margin": round(gross_margin, 2),
        "break_even_cpa": round(break_even_cpa, 2),
        "clicks_to_sale": clicks_to_sale,
        "spend_to_sale": f"${spend_to_sale}",
        "net_profit_per_sale": round(net_profit, 2),
        "verdict": verdict
    }


def print_report(metrics: dict):
    """Print a formatted unit economics report."""
    print("\n" + "=" * 50)
    print("  UNIT ECONOMICS REPORT")
    print("=" * 50)
    print(f"  Selling Price:      ${metrics['selling_price']:.2f}")
    print(f"  Cost of Goods:      ${metrics['cogs']:.2f}")
    print(f"  Gross Margin:       ${metrics['gross_margin']:.2f}")
    print(f"  Break-Even CPA:     ${metrics['break_even_cpa']:.2f}")
    print(f"  Clicks to 1 Sale:   {metrics['clicks_to_sale']}")
    print(f"  Ad Spend to Sale:   {metrics['spend_to_sale']}")
    print(f"  Net Profit/Sale:    ${metrics['net_profit_per_sale']:.2f}")
    print(f"\n  VERDICT: {metrics['verdict']}")
    print("=" * 50 + "\n")


if __name__ == "__main__":
    # Example: Sciatic Relief Hip Belt at $49.99
    metrics = calculate_unit_economics(
        selling_price=49.99,
        cogs=22.00,
        shipping_cost=0.00,      # Free shipping configured
        ad_spend_per_click=0.20, # Live CPC from Meta campaign
        conversion_rate=0.01     # 1% baseline CVR
    )
    print_report(metrics)
