# -*- coding: utf-8 -*-
{
    'name': 'Purchase Pharm',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Purchase',
    'depends': [
        'product_pharm',
        'mrp'
    ],

    'description': """

    """,
    'data': [
        'views/product_template_views.xml',
        'views/purchase_order_views.xml',
        'report/purchase_order_templates.xml',
        'report/purchase_report_views.xml',
        'security/ir.model.access.csv',
    ],

    'installable': True,
    'auto_install': False,
}
