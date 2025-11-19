# -*- coding: utf-8 -*-
{
    'name': "inherited_maintenance_equipement",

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
    'depends': ['maintenance','mrp','maint_cat_error'],

    # always loaded
    'data': [
        # 'security/ir.model.access.csv',
        'views/inherited_maintenance_equipement_view.xml',
        'views/inherited_maintenance_equipement_manu.xml',
        'views/fiche_de_vie_layout.xml',
        'views/fiche_de_vie_report.xml',
    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}