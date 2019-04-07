# -*- coding: utf-8 -*-
from odoo import models, api


class SaleJournalReport(models.AbstractModel):
    _name = 'report.sale_pharm.sale_journal_template'

    @api.model
    def _get_report_values(self, docids, data=None):
        return {
            'doc_ids': docids,
            'docs': self,
            'lines': data['lines'],
            'totals': data['totals'],
            'date_from': data['date_from'],
            'date_to': data['date_to'],
            'warehouse_ids': data['warehouse_ids'],
        }
