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
        'report/report_saleorder.xml'
    ],
    'installable': True,
    'auto_install': False,
}
