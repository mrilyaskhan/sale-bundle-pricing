# -*- coding: utf-8 -*-
{
    'name': 'Product Bundling / Kit Pricing',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Auto-apply bundle discounts when specific product combinations are sold together',
    'description': """
Product Bundling / Kit Pricing
================================
Define product bundles (e.g. Laptop + Mouse + Bag) and automatically
apply a special bundle price or discount when all products in the bundle
are present on the same Sales Order.

Features
--------
* Bundle definition: name, required products, bundle discount % or fixed price
* Auto-detection when all bundle products are added to a Sale Order
* Bundle discount applied to all matching order lines automatically
* Bundle badge shown on matching sale order lines
* Multiple bundles can apply to the same order
* "Bundle Savings" summary shown on the order form
* Bundles can be date-limited (seasonal promotions)
* Manager dashboard: most-used bundles, total savings generated
    """,
    'author': 'Ilyas Khan',
    'website': 'https://github.com/',
    'license': 'LGPL-3',
    'depends': ['sale_management'],
    'data': [
        'security/ir.model.access.csv',
        'views/bundle_views.xml',
        'views/sale_order_views.xml',
        'views/bundle_menus.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
}
