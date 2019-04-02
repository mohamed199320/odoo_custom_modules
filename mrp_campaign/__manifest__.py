# -*- coding: utf-8 -*-
{
    'name': "MRP Campaign",

    'summary': """
        Manage your production campaigns
        """,
    'author': "Osis",
    'website': "http://www.osis.dz",
    'category': 'MRP',
    'version': '12.0.1',

    'depends': [
        'mrp',
        'product_quality'
    ],
    'data': [
        'security/ir.model.access.csv',
        'data/mrp_campaign_sequence.xml',
        'views/mrp_campaign_views.xml',
        'views/mrp_production_views.xml',
        'report/mrp_campaign_template.xml',
        'report/mrp_campaign_report.xml',
        'views/menus.xml',
    ],
}
