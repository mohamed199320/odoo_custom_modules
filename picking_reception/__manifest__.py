# -*- coding: utf-8 -*-
{
    'name': "picking_reception",

    'summary': """
        Short (1 phrase/line) summary of the module's purpose, used as
        subtitle on modules listing or apps.openerp.com""",

    'description': """
        Long description of module's purpose
    """,

    'author': "My Company",
    'website': "http://www.yourcompany.com",

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/master/odoo/addons/base/module/module_data.xml
    # for the full list
    'category': 'Uncategorized',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['stock','customized_layout','quality_reception','mrp'],

    # always loaded
    'data': [
        #'security/ir.model.access.csv',
        'report/reception_report.xml',
        'report/report_layout.xml',
        'report/report_layout_mp.xml',
        'report/report_layout_mt.xml',
        'report/demande_de_controle.xml',
        'report/report_layout_of.xml',
        'report/tans_matiere.xml',
        'report/purchase_order_layout.xml',
        'report/purchase_order.xml',
        'report/odre_fabrication.xml',
        'report/bon_livraison.xml',
        'report/report_layout_bl.xml',
        'report/mrp_bom.xml',
        'report/mrp_bom_layout.xml',
        'report/report_precomande.xml',
        'report/layout_precomande.xml',
        'report/demande_app_report.xml',
        'report/demande_app_layout.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}
