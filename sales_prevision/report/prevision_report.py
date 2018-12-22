# -*- coding: utf-8 -*-

from odoo import models, api


class TCOReport(models.AbstractModel):
    _name = 'report.sales_prevision.sales_prevision_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        import pdb
        pdb.set_trace()
        return {
            'doc_ids': docids,
            'docs': self.env['sale.prevision.wizard'].browse(self.env.context.get('active_id')),
            'company': self.env.user.company_id,
            'data': data['lines']
        }
