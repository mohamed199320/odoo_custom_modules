# -*- coding: utf-8 -*-
{
    'name': "Sales Pharm",
    'summary': """
        Sales Pharm
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Sale',
    'version': '12.0.1',

    'depends': [
        'sale',
    ],
    'data': [
        'views/sale_view.xml',
        'wizard/invoice_cancel_wizard_views.xml',
        'wizard/sale_journal_wizard_views.xml',
        'report/report_saleorder.xml',
        'report/sale_journal_report.xml',
        'security/ir.model.access.csv',
    ],
    'installable': True,
    'auto_install': False,
}
