# -*- coding: utf-8 -*-
{
    'name': 'Account Report Pharm',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Account',
    'depends': [
        'stock_account_pharm',
        'product_lot_pharm',
        'product_pharm',
        'res_partner',
        'link_facture_lot',
    ],

    'description': """

    """,
    'data': [
        'report/account_invoice_report.xml',
    ],
    'installable': True,
    'auto_install': False,
}
