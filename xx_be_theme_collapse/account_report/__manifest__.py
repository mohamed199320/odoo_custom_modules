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
        'wizard/account_report_aged_partner_balance_view.xml',
        'report/report_agedpartnerbalance.xml',
    ],
    'installable': True,
    'auto_install': False,
}
