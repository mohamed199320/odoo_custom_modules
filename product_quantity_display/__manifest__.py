# -*- coding: utf-8 -*-
{
    'name': 'Product Quantity Display',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Product',
    'depends': [
        'sale',
        'account',
        'sale_stock',
        'customer_default_stock'
    ],

    'description': """
    """,
    'data': [
        'views/sale_order_views.xml',
        'views/stock_picking.xml'
    ],
    'installable': True,
    'auto_install': False,
}
