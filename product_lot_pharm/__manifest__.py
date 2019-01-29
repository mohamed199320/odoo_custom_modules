# -*- coding: utf-8 -*-
{
    'name': "Product Lot Pharm",
    'description': """
    """,
    'author': "Osis",
    'website': "https://osis.dz",
    'category': 'Product',
    'version': '0.1',
    'depends': [
        'stock',
        'product_expiry'
    ],
    'data': [
        'security/quality_assurance_security.xml',
        'security/ir.model.access.csv',
        'views/product_expiry_views.xml',
        'views/stock_location_views.xml',
        'views/product_category_views.xml',
        'views/stock_quant_views.xml',
        'views/stock_move_line_views.xml',
        'data/product_category_sequence.xml',
    ]
}
