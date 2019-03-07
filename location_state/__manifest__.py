# -*- coding: utf-8 -*-
{
    'name': "Location state",

    'summary': """
    Add field type in stock.location and create no conform operation type
         """,

    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Uncategorized',
    'version': '0.1',

    'depends': [
        'stock_liberation'
    ],

    'data': [
        # 'data/operation_type_data.xml',
        'views/stock_location_views.xml',
        'views/stock_picking_views.xml',
        'views/stock_quant_views.xml',
    ],
}
