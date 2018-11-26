# -*- coding: utf-8 -*-
{
    'name': 'LSA Product',
    'version': '0.1',
    'author': 'Osis',
    'category': 'Product',
    'depends': ['product',
                'sales_team',
                'purchase'],

    'description': """

    """,
    'data': [
        'security/product_security.xml',
        'security/ir.model.access.csv',
        'views/product_views.xml',
        'wizard/product_edit_wizard_views.xml',
        'data/product_category_type_data.xml',
    ],
    
    'installable': True,
    'auto_install': False,
}
