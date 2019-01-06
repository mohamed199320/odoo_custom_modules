# -*- coding: utf-8 -*-
{
    'name': "Sales Prevision",

    'summary': """
        This smart module allows to print your sales previsions
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Purchase',
    'version': '12.0.1',

    'depends': [
        'sales_team',
        'sale',
        'stock',
        'product_pharm',
        'account',
        'mrp',
        'customer_default_stock',
        'mrp_plan_wizard',
        'report_xls'
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/templates.xml',
        'report/prevision_template.xml',
        'report/prevision_report.xml',
        'wizard/sales_prevision_wizard_views.xml',
        'views/sales_prevision_views.xml',
        'views/stock_location_views.xml',
        'views/menus.xml',
    ],
    'qweb': ['static/src/xml/planning_button.xml'],
}
