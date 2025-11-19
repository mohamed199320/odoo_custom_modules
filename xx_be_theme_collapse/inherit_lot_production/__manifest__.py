# -*- coding: utf-8 -*-
{
    'name': "inherit_lot_production",

    'summary': """
        this module sent email to stock manager if lot has expired and its added maker of lot product
        """,

    'description': """
        this module sent email to stock manager if lot has expired and its added maker of lot product
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/12.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': [
                'mail',
        'product_expiry',
		        'product_lot_pharm',
                'product_quality',
                'stock',
                # 'mrp_production_report',
                ],
    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/stock_production_lot_view.xml',
        'views/group_alert.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
