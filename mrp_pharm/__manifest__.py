# -*- coding: utf-8 -*-
{
    'name': "MRP PHARM",

    'summary': """
        Allow manual selection of reserved lot on MRP PRODUCTION
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'MRP',
    'version': '12.0.1',

    'depends': [
        'mrp',
        'product_pharm',
        'product_expiry',
    ],
    'data': [
        'views/mrp_production_views.xml',
        'views/mrp_bom_views.xml',
        'data/picking_type_data.xml',
        'data/production_lot_sequence.xml',
        'report/mrp_production_templates.xml',
    ],
}
