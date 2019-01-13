# -*- coding: utf-8 -*-
{
    'name': "Stock blockage",

    'summary': """
        Manage stock blockage operations
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '12.0',
    'depends': [
        'stock',
        'product_quality',
        'location_state',
        'stock_liberation'
    ],

    'data': [
        'data/operation_type_data.xml',
        'views/stock_picking.xml',
        'views/menus.xml',
    ],
}
