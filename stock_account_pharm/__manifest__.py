# -*- coding: utf-8 -*-
{
    'name': 'Stock Account Pharm',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Accounting',
    'depends': [
        'sale',
        'account',
        'stock',
        'product',
        'l10n_fr',
    ],

    'description': """
    """,
    'data': [
        'views/invoice_views.xml',
        'data/discount_product_data.xml',
    ],
    'installable': True,
    'auto_install': False,
}
