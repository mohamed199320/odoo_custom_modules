# -*- coding: utf-8 -*-

from odoo import models, api


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    @api.model
    def create(self, vals_list):
        record = super(StockMoveLine, self).create(vals_list)
        if vals_list.get('qty_done') and vals_list.get('qty_done') != 0:
            self.env['audit.log'].sudo().create({
                'user_id': self.env.uid,
                'record_model': 'stock.move.line',
                'record_id': record.id,
                'note': str(self._context.get('note')),
                'new_values': '%s --> %s' % (record.location_id.display_name, record.location_dest_id.display_name),
                'quantity': record.qty_done,
                'lot_id': record.lot_id.id,
                'product_id': record.product_id.id,
            })
        return record

    @api.multi
    def write(self, vals):
        if vals.get('qty_done') and vals.get('qty_done') != 0:
            self.env['audit.log'].sudo().create({
                'user_id': self.env.uid,
                'record_model': 'stock.move.line',
                'record_id': self.id,
                'note': str(self._context.get('note')),
                'new_values': '%s --> %s' % (self.location_id.display_name, self.location_dest_id.display_name),
                'quantity': vals.get('qty_done'),
                'lot_id': self.lot_id.id,
                'product_id': self.product_id.id,
                'type': 'lot_transfer'
            })
        super(StockMoveLine, self).write(vals)
