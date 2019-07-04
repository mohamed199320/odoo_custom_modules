# -*- coding: utf-8 -*-
from odoo import models, fields


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    old_quantity = fields.Float('Old Quantity', compute="compute_old_quantity")

    def compute_old_quantity(self):
        date = self.env.context.get('to_date')
        for quant in self:
            quant.old_quantity = quant._compute_quantity(to_date=date)

    def _compute_quantity(self, to_date=False):
        self.ensure_one()
        old_quantity = self.quantity
        to_date = fields.Datetime.to_datetime(to_date)
        if to_date and to_date < fields.Datetime.now():
            MoveLine = self.env['stock.move.line']
            domain = [('state', '=', 'done'), ('date', '>', to_date)]
            domain_move_in = domain + [('lot_id', '=', self.lot_id.id), ('location_dest_id', '=', self.location_id.id)]
            domain_move_out = domain + [('lot_id', '=', self.lot_id.id), ('location_id', '=', self.location_id.id)]
            qty_in = sum(MoveLine.search(domain_move_in).mapped('qty_done'))
            qty_out = sum(MoveLine.search(domain_move_out).mapped('qty_done'))
            old_quantity = old_quantity - qty_in + qty_out
        return old_quantity
