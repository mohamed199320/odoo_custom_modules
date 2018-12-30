# -*- coding: utf-8 -*-
{
    'name': "Quality Receipt",

    'summary': """
        This module allows user to print the quality receipt at the reception of new products""",
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Purchase',
    'version': '1.0',

    'depends': [
        'stock'
    ],
    'data': [
        'report/bon_reception_template.xml',
        'report/bon_reception_report.xml',
    ],
}