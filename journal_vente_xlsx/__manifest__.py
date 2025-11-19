# -*- coding: utf-8 -*-
{
    'name': 'Sales Journal Excel Report',
    'version': '12.0.1.0.0',
    'category': 'Sales',
    'summary': 'Generate Excel report for Sales Journal',
    'description': """
        This module generates Excel reports for sales journal data
        including invoices and refunds with warehouse breakdown.
    """,
    'author': 'Your Company',
    'website': 'https://yourcompany.com',
    'depends': ['sale', 'account', 'stock'],
    'data': [
        'views/wizard_views.xml',
        'views/report_actions.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}