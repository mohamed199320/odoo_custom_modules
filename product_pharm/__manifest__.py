# -*- coding: utf-8 -*-
{
    'name': 'Product Pharm',
    'version': '0.1',
    'author': 'Osis',
    'website': "https://osis.dz",
    'category': 'Product',
    'depends': [
        'product',
        'sale',
        'purchase',
        'purchase_stock',
        'account'
    ],

    'description': """

    """,
    'data': [
        'security/product_security.xml',
        'security/ir.model.access.csv',
        'views/product_template_views.xml',
        'views/product_product_views.xml',
        'views/product_category_views.xml',
        'views/product_supplierinfo_views.xml',
        'views/product_maker_views.xml',
        'views/product_dci_views.xml',
        'views/menu.xml',
        'data/product_category_type_data.xml',
        'data/product_storage_rules_data.xml',
        'data/product_procurement_type_data.xml',
        'data/product_activity_type.xml',
    ],

    'installable': True,
    'auto_install': False,
}
