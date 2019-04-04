# -*- coding: utf-8 -*-
{
    'name': "Stock Balance",

    'summary': """
        Display detailed stock balance report""",

    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Tools',
    'version': '12.0.1',
    'depends': [
        'stock',
        'purchase',
        'sale',
        'report_xls'
    ],
    'data': [
        'security/ir.model.access.csv',
        'wizard/stock_valuation_wizard_views.xml',
        'reports/stock_valuation_pdf_report.xml',
        'views/menus.xml',
        'views/templates.xml',
    ]
}
