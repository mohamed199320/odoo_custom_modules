# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.addons import decimal_precision as dp


class AccountInvoiceLine(models.Model):
    _inherit = 'account.invoice.line'

    move_id = fields.Many2one(
        'stock.move',
        'Stock move',
        compute='compute_moves'
    )
    move_line_ids = fields.Many2many(
        'stock.move.line',
        'Stock move lines',
        compute='compute_moves'
    )
    lot_ids = fields.Many2many(
        'stock.production.lot',
        'invoice_line_lot_rel',
        string='Lots',
        compute='compute_moves',
        store=True
    )

    ppa = fields.Float(
        string='P.P.A',
        track_visibility='always',
        related="product_id.ppa",
        digits=dp.get_precision('Product Price')
    )

    pph = fields.Float(
        string='P.P.H',
        track_visibility='always',
        related="product_id.pph",
        digits=dp.get_precision('Product Price')
    )

    shp = fields.Float(
        string='S.H.P',
        track_visibility='always',
        related="product_id.shp",
        digits=dp.get_precision('Product Price')
    )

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
            if move_id:
                move_id = move_id.filtered(lambda m: m.id == min(move_id.ids))
            invoice_line.move_id = move_id
            invoice_line.move_line_ids = invoice_line.move_id.move_line_ids.filtered(
                lambda ml: sum(invoice_line.move_id.returned_move_ids.mapped('move_line_ids').filtered(
                    lambda rml: rml.lot_id == ml.lot_id
                ).mapped('qty_done')) < ml.qty_done
            )

    # @api.depends('sale_line_ids')
    # def compute_moves(self):
    #     customer_location = self.env.ref('stock.stock_location_customers')
    #     lots = []
    #
    #     def get_returns(move_line_ids):
    #         res = []
    #         for ml in move_line_ids:
    #             if ml.location_id == customer_location:
    #                 res.append(ml)
    #         return res
    #
    #     def get_moves_by_lot(move_line_ids, lot_id):
    #         res = []
    #         for ml in move_line_ids:
    #             if ml.lot_id == lot_id:
    #                 res.append(ml)
    #         return res
    #
    #     def get_deliveries(move_line_ids):
    #         res = []
    #         for ml in move_line_ids:
    #             if ml.location_dest_id == customer_location:
    #                 res.append(ml)
    #         return res
    #
    #     for invoice_line in self:
    #         move_line_ids = invoice_line.mapped('sale_line_ids.sale_id.picking_ids.move_ids_without_package.move_line_ids')
    #         move_line_ids.filtered(lambda ml: ml.product_id == invoice_line.product_id)
    #         returns = get_returns(move_line_ids)
    #         deliveries = get_deliveries(move_line_ids)
    #         for delivery in deliveries:
    #             if sum([r.qty_done for r in get_moves_by_lot(returns, delivery.lot_id)]) < delivery.qty_done:
    #                 lots.append(delivery.lot_id)
    #         invoice_line.lot_ids = lots
