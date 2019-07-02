# -*- coding: utf-8 -*-
{
    'name': "MRP PHARM",

    'summary': """
        Allow manual selection of reserved lot on MRP PRODUCTION
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'MRP',
    'version': '12.0.2',

    'depends': [
        'mrp',
        'product_pharm',
        'product_quality',
    ],
    'data': [
        'data/picking_type_data.xml',
        'data/production_lot_sequence.xml',
        'data/bom_activity_type.xml',
        'views/mrp_production_views.xml',
        'views/mrp_bom_views.xml',
        'views/stock_move_views.xml',
        'views/mrp_workorder_views.xml',
        'views/product_category_views.xml',
        'views/menus.xml',
        'report/mrp_production_templates.xml',
    ],
}
