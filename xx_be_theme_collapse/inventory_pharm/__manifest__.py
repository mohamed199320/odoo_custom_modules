# -*- coding: utf-8 -*-
{
    'name': "Inventory PHARM",

    'summary': """
        Add life date on inventory line list  view
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Stock',
    'version': '12.0.1',

    'depends': [
        'stock',
        'product_expiry',
    ],
    'data': [
        'views/stock_inventory_views.xml',
        'views/stock_picking_views.xml',
        'report/account_invoice_report.xml',
    ],
}
