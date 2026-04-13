"""
Conversion Funnel Diagnostic Engine
Ranks failure categories by probability and outputs exact fixes.
"""

FAILURE_CATEGORIES = {
    "funnel_friction": {
        "description": "Technical obstacles preventing checkout completion",
        "signals": ["shipping fee mismatch", "broken buttons", "slow page load"],
        "fixes": [
            "Audit shipping zones via API — ensure free shipping threshold matches storefront banner",
            "Run end-to-end checkout simulation with a test order",
            "Check page load speed on mobile (target < 3 seconds)"
        ]
    },
    "price_resistance": {
        "description": "Product price too high relative to perceived value",
        "signals": ["high click rate but 0 conversions", "cart abandonment at checkout"],
        "fixes": [
            "Drop price by 20-30% and set compare_at_price to trigger Sale badge",
            "Add bundle offer (product + accessory) to increase perceived value",
            "Add payment plan messaging near CTA button"
        ]
    },
    "trust_deficit": {
        "description": "Customer does not trust the store or brand",
        "signals": ["new domain", "no reviews", "generic store name"],
        "fixes": [
            "Add minimum 5 verified product reviews before running paid ads",
            "Display trust badges (Secure Checkout, Money-Back Guarantee) below CTA",
            "Show real product images — no stock photos"
        ]
    },
    "offer_mismatch": {
        "description": "Product does not solve a felt, urgent problem",
        "signals": ["low add-to-cart rate despite high clicks"],
        "fixes": [
            "Rewrite headline to focus on the specific outcome, not the product feature",
            "Add 'Aha Mechanism' — explain WHY this product works differently",
            "Bundle with complementary product to increase perceived value"
        ]
    },
    "product_market_fit": {
        "description": "Market does not want this product at any price",
        "signals": ["0 sales after 200+ clicks at multiple price points"],
        "fixes": [
            "Kill the product. Pivot to a new product in the same niche",
            "Survey 5 people in the target demographic before spending further"
        ]
    }
}


def diagnose(spent: float, clicks: int, sales: int, cpc: float):
    """
    Run a structured diagnostic based on campaign data.

    Args:
        spent: Total ad spend in dollars
        clicks: Total link clicks
        sales: Total conversions / purchases
        cpc: Cost per click
    """
    cvr = (sales / clicks * 100) if clicks > 0 else 0

    print(f"\n{'='*55}")
    print("  CONVERSION FUNNEL DIAGNOSTIC")
    print(f"{'='*55}")
    print(f"  Spend: ${spent:.2f} | Clicks: {clicks} | Sales: {sales}")
    print(f"  CVR: {cvr:.2f}% | CPC: ${cpc:.2f}")
    print(f"{'='*55}\n")

    if sales == 0 and clicks < 50:
        print("⚠️  Insufficient data. Minimum 100 clicks required for diagnosis.")
        return

    if sales == 0 and clicks >= 100:
        print("🔴 CRITICAL: 0 conversions on 100+ clicks.\n")
        print("Ranked failure probabilities:\n")

        ranked = [
            ("1", "funnel_friction", "95% (if recently launched — always check first)"),
            ("2", "price_resistance", "60%"),
            ("3", "trust_deficit", "40%"),
            ("4", "offer_mismatch", "25%"),
            ("5", "product_market_fit", "10% (only after testing above fixes)")
        ]

        for rank, key, probability in ranked:
            category = FAILURE_CATEGORIES[key]
            print(f"  [{rank}] {key.upper().replace('_', ' ')} — {probability}")
            print(f"       Exact Fixes:")
            for fix in category['fixes']:
                print(f"       → {fix}")
            print()

    elif cvr < 1.0:
        print(f"⚠️  CVR of {cvr:.2f}% is below 1% baseline. Review pricing and trust signals.")
    else:
        print(f"✅ CVR of {cvr:.2f}% — funnel is performing. Consider scaling budget.")


if __name__ == "__main__":
    # Simulate our actual campaign data
    diagnose(spent=61.32, clicks=224, sales=0, cpc=0.27)
