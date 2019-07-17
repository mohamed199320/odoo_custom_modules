# -*- coding:utf-8 -*-
from odoo import models, api


class SalePrevisionWizard(models.TransientModel):
    _inherit = "sale.prevision.wizard"

    @api.multi
    def compute_prevision_lines(self):
        data = super(SalePrevisionWizard, self).compute_prevision_lines()
        lines = data.get('lines')
        updated_lines = []
        for line in lines:
            prevision_line_id = self.env['sale.prevision'].search([
                ('fiscal_year_id', '=', self.fiscal_year_id.id)
            ], limit=1).mapped('prevision_line_ids').filtered(
                lambda pl: pl.product_template_id.id == line.get('product_id')
            )
            if len(prevision_line_id) > 0:
                prevision_line_id = prevision_line_id[0]
            initial_qty = prevision_line_id.initial_qty
            new_qty = line['must_be_produced'] - initial_qty
            line['must_be_produced'] = new_qty if new_qty >= 0 else 0
            updated_lines.append(dict(line, initial_qty=initial_qty))
        data['lines'] = updated_lines
        return data
