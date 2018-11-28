# -*- coding: utf-8 -*-
{
    'name': 'Audit Pharm',
    'version': '0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Stock',
    'depends': [
        'product_lot_pharm',
        'product_pharm',
    ],

    'description': """

    """,
    'data': [
        'views/product_template_views.xml',
        'views/product_product_views.xml',
        'views/stock_production_lot_views.xml',
        'wizard/audit_wizard_views.xml',
    ],
    
    'installable': True,
    'auto_install': False,
}
