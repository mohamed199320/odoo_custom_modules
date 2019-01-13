# -*- coding: utf-8 -*-

from odoo import models, api, fields


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    lot_life_date = fields.Datetime('Life date')

    @api.onchange('lot_id')
    def on_lot_id_change(self):
        if self.lot_id:
            self.lot_life_date = self.lot_id.life_date
        else:
            self.lot_life_date = False

    @api.multi
    def write(self, vals):
        res = super(StockMoveLine, self).write(vals)
        if vals.get('lot_id'):
            lot_id = self.env['stock.production.lot'].browse(vals.get('lot_id'))[0]
            if not lot_id.life_date:
                lot_id.life_date = self.lot_life_date
        return res
