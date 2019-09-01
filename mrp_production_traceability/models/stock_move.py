# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


class StockMove(models.Model):
    _inherit = 'stock.move'

    @api.depends('production_id')
    def _track_lot(self):
        for move in self:
            component_lot = move.manual_move_line_ids.mapped(
                'lot_id').filtered(
                lambda r: r.product_id == move.product_id)
            move.component_lot = [(6, 0, component_lot.ids)]

    component_lot = fields.Many2many('stock.production.lot',
                                     compute='_track_lot',
                                     string="Track Production Lots",
                                     store=True)
