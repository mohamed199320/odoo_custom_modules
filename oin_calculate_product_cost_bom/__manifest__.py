# -*- encoding: utf-8 -*-
# Part of Odoo IT now.See LICENSE file for full copyright and licensing details

{
    'name': 'Calculate Product Cost from BOM',
    'version': '11.0.0',
    'category': 'Extra Tools',
    'summary': 'Calculate Product Cost from BOM',
    'depends': ['mrp'],
    'description': """
Calculate Product Cost from BOM
""",

    'author': "Odoo IT now",
    'website': "http://www.odooitnow.com/",

    'data': [
        'views/mrp_bom_view.xml',
        'views/product_view.xml'
    ],
    'images': ['images/OdooITnow_screenshot.png'],

    "price": 10,
    "currency": 'EUR',

    'installable': True,
    'application': True,
    'auto_install': False
}
