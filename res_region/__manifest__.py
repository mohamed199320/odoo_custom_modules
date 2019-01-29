# -*- coding: utf-8 -*-
{
    'name': 'Algeria - Regions',
    'version': '12.0.1.0.0',
    'description': """Adds extra functionality and configuration to Odoo """,
    'summary': 'Regions of Algeria',
    'author': 'Osis',
    'website': '',
    'license': 'AGPL-3',
    'category': 'Tools',
    'depends': [
        'sale',
    ],
    'images': ['static/description/banner.png'],
    'data': [
        'security/ir.model.access.csv',
        'data/wilaya.xml',
        'data/commune.xml',
        'views/res_commune.xml'
    ]
}
