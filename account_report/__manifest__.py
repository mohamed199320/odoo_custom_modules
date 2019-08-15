# -*- coding: utf-8 -*-
{
    'name': 'Account Report',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Account',
    'depends': [
        'account',
    ],

    'description': """
        Add Accounting reports to account module
    """,
    'data': [
        'report/account_report_payment_receipt_templates.xml',
        'report/account_invoice_report_view.xml',
    ],
    'installable': True,
    'auto_install': False,
}
