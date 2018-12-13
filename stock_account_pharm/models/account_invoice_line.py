# -*- coding: utf-8 -*-

from odoo import models, fields, api
<<<<<<< HEAD
from odoo.addons import decimal_precision as dp
=======
>>>>>>> master


class AccountInvoiceLine(models.Model):
    _inherit = 'account.invoice.line'

    move_id = fields.Many2one('stock.move',
                              'Stock move',
                              compute='compute_moves')
    lot_ids = fields.Many2many('stock.production.lot',
                               string='Lots',
                               compute='compute_moves')

<<<<<<< HEAD
    price_subtotal_brut = fields.Float(string='Amount', digits=dp.get_precision('Account'),
                                       store=True, readonly=True, compute='_compute_price_brut', default=0.0)
    total_included = fields.Float(string='Total Included', digits=dp.get_precision('Account'),
                                  store=True, readonly=True, compute='_compute_price_brut', default=0.0)
    discount_amount = fields.Float(string='Discount Amount', digits=dp.get_precision('Account'),
                                   store=True, readonly=True, compute='_compute_price_brut', default=0.0)

    @api.depends('price_unit', 'discount', 'invoice_line_tax_ids', 'quantity',
                 'product_id', 'invoice_id.partner_id', 'invoice_id.currency_id')
    def _compute_price_brut(self):
        for invoice_line in self:
            price = invoice_line.price_unit
            taxes = invoice_line.invoice_line_tax_ids.compute_all(price_unit=price,
                                                                  currency=invoice_line.invoice_id.currency_id,
                                                                  quantity=invoice_line.quantity,
                                                                  product=invoice_line.product_id,
                                                                  partner=invoice_line.invoice_id.partner_id)
            invoice_line.price_subtotal_brut = taxes['total_excluded']
            invoice_line.total_included = taxes['total_included']
            invoice_line.discount_amount = invoice_line.price_subtotal_brut * invoice_line.discount / 100
            if invoice_line.invoice_id:
                invoice_line.price_subtotal_brut = invoice_line.invoice_id.currency_id.round(
                    invoice_line.price_subtotal_brut)
                invoice_line.total_included = invoice_line.invoice_id.currency_id.round(invoice_line.total_included)

    @api.depends('sale_line_ids')
    def compute_moves(self):
        for invoice_line in self:
            invoice_line.lot_ids = invoice_line.mapped('sale_line_ids.move_ids.move_line_ids.lot_id')
            move_id = invoice_line \
                .mapped('sale_line_ids.move_ids') \
                .filtered(lambda move: move.product_id == invoice_line.product_id)
            invoice_line.move_id = move_id[0] if move_id and len(move_id) > 0 else move_id
=======
    @api.depends('invoice_id.picking_ids')
    def compute_moves(self):
        for invoice_line in self:
            move_ids = invoice_line.invoice_id.picking_ids.mapped('move_ids_without_package')
            move_id = move_ids.filtered(lambda move: move.product_id == invoice_line.product_id)
            if move_id:
                invoice_line.move_id = move_id[0]
                lot_ids = [(6, 0, invoice_line.move_id.move_line_ids.mapped('lot_id').ids)]
                invoice_line.lot_ids = lot_ids
>>>>>>> master
