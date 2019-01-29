# -*- coding: utf-8 -*-

from odoo import models, api


class ReceptionReport(models.AbstractModel):
    _name = 'report.quality_reception.bon_reception_report'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'doc_ids': docids,
            'docs': self.env['stock.picking'].browse(docids),
            'company': self.env.user.company_id,
        }
