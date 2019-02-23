# -*- coding: utf-8 -*-
{
    'name': "Stock liberation",

    'summary': """
        Manage stock liberation operations
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '0.1',
    'depends': [
        'stock',
        'product_quality',
        'report_xls',
    ],

    'data': [
        'data/operation_type_data.xml',
        'views/stock_picking_type.xml',
        'views/stock_picking.xml',
        'views/stock_quant_views.xml',
        'views/stock_move_operation_views.xml',
        'wizard/liberation_pf_wizard_views.xml',
        'views/menus.xml',
    ],
}
