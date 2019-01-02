# -*- encoding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

{
    'name': 'MRP Pharm',
    'version': '1.0',
    'category': 'Manufacturing',
    'summary': """Work Orders, Planing, Stock Reports.""",
    'depends': ['mrp','mrp_pharm','barcodes'],
    'description': """""",
    'data': [
        'views/mrp_production_views.xml',
        'views/mrp_workcenter_views.xml',
    ],
    'application': False,
}
