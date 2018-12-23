# -*- coding: utf-8 -*-
{
    'name': "product quality ls",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,

    'author': "Osis",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/12.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base',
                'stock',
                'product_expiry',
                'mail',
                'product_lot_pharm',
                'product_pharm'
                ],

    # always loaded
    'data': [
        'security/ir.model.access.csv',
        'views/configuration_ext_views.xml',
        'views/stock_production_lot_views.xml',
        'views/stock_quant_views.xml',
        'views/menus.xml',
        'data/mail_alert_cron.xml',
    ],
}
