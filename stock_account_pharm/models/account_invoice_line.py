# -*- coding: utf-8 -*-

from odoo import models, fields, api


class AccountInvoiceLine(models.Model):
    _inherit = 'account.invoice.line'

    move_id = fields.Many2one('stock.move',
                              'Stock move',
                              compute='compute_moves')
    lot_ids = fields.Many2many('stock.production.lot',
                               string='Lots',
                               compute='compute_moves')

    @api.depends('invoice_id.picking_ids')
    def compute_moves(self):
        for invoice_line in self:
            move_ids = invoice_line.invoice_id.picking_ids.mapped('move_ids_without_package')
            move_id = move_ids.filtered(lambda move: move.product_id == invoice_line.product_id)
            if move_id:
                invoice_line.move_id = move_id[0]
                lot_ids = [(6, 0, invoice_line.move_id.move_line_ids.mapped('lot_id').ids)]
                invoice_line.lot_ids = lot_ids
