# -*- coding: utf-8 -*-
{
    'name': "Stock liberation",

    'summary': """
        Manage stock liberation operations
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '0.1',
    'depends': ['base',
                'stock',
                'product_quality'],

    'data': [
        'data/operation_type_data.xml',
        'views/stock_picking_type.xml',
        'views/stock_picking.xml',
        'views/menus.xml',
    ],
}
