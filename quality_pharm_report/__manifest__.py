# -*- coding: utf-8 -*-
{
    'name': "Quality report pharm",

    'summary': """
        Useful report for Quality module
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '12.0.1',
    'depends': [
        'stock',
        'product_pharm',
        'product_quality',
        'stock_liberation',
        'report_xls',
    ],

    'data': [
        'wizard/dangerous_product_balance_wizard_views.xml',
        'wizard/liberation_pf_wizard_views.xml',
        'views/menus.xml',
    ],
}
