# -*- coding: utf-8 -*-
{
    'name': "Product quality ls",

    'summary': """
        Alert users when stock expire by mail alert""",

    'author': "Osis",
    'website': "http://www.osis.dz",

    'category': 'Uncategorized',
    'version': '0.1',

    'depends': ['base',
                'stock',
                'product_expiry',
                'mail',
                'product_lot_pharm',
                'product_pharm'
                ],
    'data': [
        'security/ir.model.access.csv',
        'views/configuration_ext_views.xml',
        'views/stock_production_lot_views.xml',
        'views/stock_quant_views.xml',
        'views/menus.xml',
        'views/product_template_views.xml',
        'data/mail_alert_cron.xml',
    ],
}
