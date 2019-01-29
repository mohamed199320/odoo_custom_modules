# -*- coding: utf-8 -*-
{
    'name': "Stock Quants Tracking",

    'summary': """
        Allow tracking the source of stock.quants records
        """,
    'author': "Osis",
    'website': "www.osis.dz",
    'version': '12.0',
    'depends': [
        'stock',
        'sale',
        'mrp_pharm',
    ],

    'data': [
        'security/ir.model.access.csv',
        'views/quant_views.xml',
    ],
}
