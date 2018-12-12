# -*- coding: utf-8 -*-
{
    'name': "Purchase Tco",

    'summary': """
        This module allows print of TCO
        """,

    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Purchase',
    'version': '0.1',

    'depends': ['internal_proc_order'],
    'data': [
        'security/ir.model.access.csv',
        'report/tco_template.xml',
        'report/tco_report.xml',
        'views/tender_order_views.xml',
        'views/purchase_views.xml',
        'data/tender_order_sequence.xml',
    ],
}