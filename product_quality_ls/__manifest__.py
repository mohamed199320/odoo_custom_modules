# -*- coding: utf-8 -*-
{
    'name': "Product quality",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['product_expiry',
                'mail',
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
