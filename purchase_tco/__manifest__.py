# -*- coding: utf-8 -*-
{
    'name': "Purchase offer comparison table",

    'summary': """
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Purchase',
    'version': '12.0.1',

    'depends': [
        'internal_proc_order',
        'report_xls',
    ],
    'data': [
        'security/ir.model.access.csv',
        'report/tco_template.xml',
        'report/tco_report.xml',
        'views/tender_order_views.xml',
        'views/purchase_views.xml',
        'views/res_partner_views.xml',
        'views/stock_picking_views.xml',
        'views/supplier_valuation.xml',
        'views/menus.xml',
        'wizard/supplier_valuation_wizard_views.xml',
        'data/tender_order_sequence.xml',
    ],
}
