# -*- coding: utf-8 -*-
{
    'name': "Product quality ls",

    'summary': """
        Alert users when stock expire by mail alert
        Add menus of stock depending on expiry states
        archive mrp bom when created
        """,

    'author': "Osis",
    'website': "http://www.osis.dz",

    'category': 'Quality',
    'version': '12.0.1',

    'depends': [
                'mail',
                'product_lot_pharm',
                'sales_prevision',
                # 'mrp_production_report',
                ],
    'data': [
        'security/ir.model.access.csv',
        'views/configuration_ext_views.xml',
        'views/stock_production_lot_views.xml',
        'views/stock_quant_views.xml',
        'views/mrp_bom_views.xml',
        'views/product_product_views.xml',
        'views/stock_move_views.xml',
        'views/menus.xml',
        'views/product_template_views.xml',
        'data/mail_alert_cron.xml',
        'data/improper_stock_data.xml',
        'data/expired_stock_data.xml',
        'data/improper_stock_activity_type.xml',
    ],
}
