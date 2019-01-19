# -*- coding: utf-8 -*-

from odoo import models, api


class MaterialPlanListReport(models.AbstractModel):
    _name = 'report.mrp_plan_wizard.mrp_plan_list'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'doc_ids': docids,
            'docs': self.env['mrp.plan.wizard'].search([
                ('id', 'in', docids)
            ]),
        }
