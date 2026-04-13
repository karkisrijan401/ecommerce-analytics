# 📊 E-Commerce Analytics Engine

A real-time unit economics and conversion analytics toolkit for DTC (Direct-to-Consumer) e-commerce operators. Built from live campaign data running a $50/day Meta Ads campaign.

## 🚀 What This Does

Gives dropshippers and e-commerce operators a clear, mathematical view of their funnel health — replacing gut feelings with hard numbers.

## 📦 Modules

### `unit_economics.py`
Calculates break-even CPA, gross margin, and net profit at any volume level.

```python
from unit_economics import calculate_unit_economics

result = calculate_unit_economics(
    selling_price=49.99,
    cogs=22.00,
    shipping_cost=0,       # Free shipping
    ad_spend_per_click=0.20,
    conversion_rate=0.01   # 1%
)

print(result)
# {
#   'gross_margin': 27.99,
#   'break_even_cpa': 27.99,
#   'clicks_to_break_even': 140,
#   'spend_to_break_even': '$28.00',
#   'verdict': 'PROFITABLE at 1% CVR'
# }
```

### `conversion_diagnostics.py`
Runs a structured diagnostic across 5 failure categories:
- Trust Deficit
- Offer/Value Mismatch  
- Price Resistance
- Product-Market Fit
- Funnel Friction

Returns a ranked list of probable failure points with exact remediation steps.

### `campaign_monitor.py`
Pulls live metrics from Facebook Marketing API and calculates derived KPIs (CPC, CTR, ROAS) in real-time.

```bash
python campaign_monitor.py --account-id 847904505711335
```

**Sample Output:**
```
📊 Campaign: New Sales Campaign
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
💰 Spent:      $61.32
👁️ Impressions: 11,327
🖱️ Clicks:     224
💵 CPC:        $0.27
📈 CTR:        1.98%
🛒 Purchases:  0
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
⚠️ STATUS: Kill-switch threshold approaching.
   Recommendation: Price pivot to $49.99
```

## ⚙️ Setup

```bash
git clone https://github.com/YOUR_USERNAME/ecommerce-analytics
cd ecommerce-analytics
pip install -r requirements.txt
```

Create `.env` file:
```
META_ACCESS_TOKEN=your_token
META_AD_ACCOUNT_ID=act_YOUR_ACCOUNT_ID
SHOPIFY_ACCESS_TOKEN=your_shopify_token
SHOPIFY_STORE_URL=https://your-store.myshopify.com
```

## 🔧 Requirements

```
requests>=2.28.0
python-dotenv>=1.0.0
```

## 📄 License

MIT License
