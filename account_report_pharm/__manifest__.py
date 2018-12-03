# -*- coding: utf-8 -*-
{
    'name': 'Account Report  Pharm',
    'version': '12.0.1',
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
        'security/ir.model.access.csv',
        'views/audit_log_views.xml',
        'views/product_template_views.xml',
        'views/templates.xml',
        'wizard/audit_wizard_views.xml',
    ],
    'qweb': ['static/src/xml/secure_edit_buttons.xml'],
    'installable': True,
    'auto_install': False,
}
