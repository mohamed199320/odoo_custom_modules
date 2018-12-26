# -*- coding:utf-8 -*-

from odoo import models, fields, api


class StockMove(models.Model):
    _inherit = "stock.move"

    manual_selected_lot_ids = fields.Many2many(
        'stock.production.lot',
        string='Reserved Lots',
        store=True,
        readonly=False,
        compute='compute_selected_lot_ids'
    )

    @api.onchange('active_move_line_ids')
    @api.depends('active_move_line_ids')
    def compute_selected_lot_ids(self):
        for move in self:
            lot_ids = move.active_move_line_ids.mapped('lot_id')
            if lot_ids:
                move.manual_selected_lot_ids = lot_ids
