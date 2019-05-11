# -*- coding: utf-8 -*-

from odoo import models, api


class SalePrevisionReport(models.AbstractModel):
    _name = 'report.sales_prevision.sales_prevision_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'doc_ids': docids,
            'docs': self.env['sale.prevision.wizard'].browse(self.env.context.get('active_id')),
            'company': self.env.user.company_id,
            'data': data['lines'],
            'warehouse_ids': self.env['stock.warehouse'].browse(data['warehouse_ids']),
            'location_ids': self.env['stock.location'].browse(data['location_ids']),
        }
