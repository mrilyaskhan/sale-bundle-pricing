# Product Bundling / Kit Pricing — Odoo 18 Module

A custom Odoo module that automatically applies **bundle discounts** when
specific product combinations appear together on a Sales Order — no manual
discount entry needed.

![Product Bundle Screenshot](static/description/screenshot.png)

## 🚀 Features

- Define **Product Bundles**: required products + discount % or fixed price
- **One-click "Apply Bundles"** scans the order and auto-applies matching bundles
- Bundle discount applied to all matching order lines instantly
- **Bundle tag** shown on each matched order line
- **"Bundle Savings"** summary banner on the order form
- Multiple bundles can apply to the same order simultaneously
- **Date-limited** bundles (seasonal or promotional)
- Manager dashboard: all active bundles with product configuration

## 🧩 Why this module?

Odoo has pricelists and manual discounts but no automatic bundle/combo
pricing. Retailers and distributors who run "buy laptop + mouse + bag,
get 15% off" promotions manage this manually or in Excel. This module
automates bundle detection and discount application directly on the
Sales Order.

## ⚙️ Installation

```bash
cp -r sale_bundle_pricing /path/to/odoo/addons/
# Odoo > Apps > Update Apps List > Install
# Sales > Product Bundles > Create bundles
```

## 🛠 Tech Stack

- Odoo 18 (Python, ORM, QWeb/XML views)
- `sale_management` as base dependency
- Three custom models, auto-detection logic, computed savings

## 📁 Module Structure

```
sale_bundle_pricing/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── product_bundle.py
│   ├── product_bundle_line.py
│   └── sale_order.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── bundle_views.xml
    ├── sale_order_views.xml
    └── bundle_menus.xml
```

## 👤 Author

**Ilyas Khan** — Odoo & Python Developer (4+ years experience)
Available for freelance Odoo customization, ERP integrations & automation.

## 📄 License

LGPL-3
