# -*- coding: utf-8 -*-
{
    'name': "Stock Lock",

    'summary': """
        Manage stock lock operations
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '12.0',
    'depends': [
        'stock',
        'product_quality',
        'location_state',
        'stock_quant_tracking',
        'stock_liberation'
    ],

    'data': [
        'data/operation_type_data.xml',
        'views/stock_picking.xml',
        'views/stock_production_lot_views.xml',
        'wizard/lot_lock_wizard_views.xml',
        'wizard/lot_unlock_wizard_views.xml',
    ],
}
