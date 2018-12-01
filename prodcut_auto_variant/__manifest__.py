# -*- coding: utf-8 -*-
{
    'name': 'Product Auto Variant',
    'version': '12.0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Product',
    'depends': [
        'product_pharm',
    ],

    'description': """

    """,
    'data': [
        'views/product_template_views.xml',
        'wizard/product_product_auto_create_views.xml',
        'data/product_attribute_data.xml',
    ],

    'installable': True,
    'auto_install': False,
}
