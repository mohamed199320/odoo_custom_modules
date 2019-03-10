# -*- coding: utf-8 -*-

from odoo import models, api


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    @api.onchange('product_id')
    def on_product_change(self):
        res = {
            'domain': {
                'lot_id': []
            }
        }
        if self.product_id:
            res['domain']['lot_id'].append(('product_id', '=', self.product_id.id))
        return res
