# -*- coding: utf-8 -*-
{
    'name': 'Material Planning Wizard',
    'summary': "Material Planning Wizard for BoM",
    'category': 'Manufacturing',
    "version": "12.0.1",
    'depends': [
        'mrp','stock'
    ],
    "author": "WT-IO-IT GmbH, Wolfgang Taferner",
    "website": "https://www.wt-io-it.at",
    "license": 'AGPL-3',
    "contributors": [
        "Wolfgang Taferner (WT-IO-IT GmbH)"
    ],
    'images': [
        'static/description/main_screenshot.jpg'
    ],
    'data': [
        'security/mrp_planning_security.xml',
        'security/ir.model.access.csv',
        'wizard/material_plan_wizard_views.xml',
        'wizard/menus.xml',
        'report/report_mrp_plan.xml',
        'report/material_plan_list_report.xml',
        'report/report_mrp_plan.xml',
    ],
    'installable': True,
    'auto_install': False,
}
