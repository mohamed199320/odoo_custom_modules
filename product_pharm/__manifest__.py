# -*- coding: utf-8 -*-
{
    'name': 'Product Pharm',
    'version': '0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Product',
    'depends': ['product',
                'sale',
                'purchase'],

    'description': """

    """,
    'data': [
        'security/product_security.xml',
        'security/ir.model.access.csv',
        'views/product_template_views.xml',
        'views/product_product_views.xml',
	'views/product_category_views.xml',
        'wizard/product_edit_wizard_views.xml',
        'data/product_category_type_data.xml',
    ],
    
    'installable': True,
    'auto_install': False,
}
