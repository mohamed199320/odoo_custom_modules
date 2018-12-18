# -*- coding: utf-8 -*-
{
    'name': "Stock valuation",

    'summary': """
        Add stock valuation valuation feature to inventory management""",

    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Tools',
    'version': '1.0',
    'depends': ['base',
                'stock',
                'sale'],
    'data': [
        'wizard/stock_valuation_wizard_views.xml',
        'reports/stock_valuation_pdf_report.xml',
        'views/menus.xml',
        'views/templates.xml',
    ]
}