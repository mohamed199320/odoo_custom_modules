# -*- coding: utf-8 -*-

<<<<<<< HEAD
import num2words

from odoo import models, api, fields
from odoo.addons import decimal_precision as dp
=======
from odoo import models, api, fields, _
>>>>>>> master


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

<<<<<<< HEAD
    sale_ids = fields.Many2many(
        "sale.order",
        "sale_invoice_rel",
        "invoice",
        "sale_id",
        string='Sales',
        readonly=True,
        copy=False
    )

    picking_ids = fields.One2many('stock.picking',
                                  'invoice_id',
                                  string='Stock pickings',
                                  store=True,
                                  compute='compute_picking_ids')

    amount_brut = fields.Float(string='Gross', digits=dp.get_precision('Account'),
                               store=True, readonly=True, compute='_compute_amount',
                               track_visibility='always')

    amount_ht = fields.Float(string='Amount HT', digits=dp.get_precision('Account'),
                             store=True, readonly=True, compute='_compute_amount',
                             track_visibility='always')

    amount_with_service = fields.Float(string='With service', digits=dp.get_precision('Account'),
                                       store=True, readonly=True, compute='_compute_amount',
                                       track_visibility='always')

    amount_without_service = fields.Float(string='Without service', digits=dp.get_precision('Account'),
                                          store=True, readonly=True, compute='_compute_amount',
                                          track_visibility='always')

    amount_discount = fields.Float(string='Discount', digits=dp.get_precision('Account'),
                                   store=True, readonly=True, compute='_compute_amount',
                                   track_visibility='always')

    amount_global_discount = fields.Float(string='Extra discount', digits=dp.get_precision('Account'),
                                          store=True, readonly=True, compute='_compute_amount',
                                          track_visibility='always')

    amount_without_tax = fields.Float(string='Duty-free amount', digits=dp.get_precision('Account'),
                                      store=True, readonly=True, compute='_compute_amount',
                                      track_visibility='always')

    @api.depends('sale_ids')
    def compute_picking_ids(self):
        for invoice in self:
            invoice.picking_ids = invoice.mapped('sale_ids.picking_ids')

    @api.depends('invoice_line_ids.price_subtotal', 'tax_line_ids.amount')
    def _compute_amount(self):
        extra_discount = [
            self.env.ref('stock_account_pharm.extra_discount_product'),
            self.env.ref('stock_account_pharm.extra_discount_product_taxed')
        ]
        for invoice in self:
            invoice.amount_brut = sum((line.price_unit * line.quantity) for line in invoice.invoice_line_ids)

            invoice.amount_without_service = sum(
                (line.price_unit * line.quantity) for line in
                invoice.invoice_line_ids.filtered(lambda line: line.product_id.type != 'service'))

            invoice.amount_with_service = sum(
                (line.price_unit * line.quantity) for line in invoice.invoice_line_ids.filtered(
                    lambda line: line.product_id.type == 'service' and line.product_id != extra_discount))

            invoice.amount_discount = sum(
                (line.price_subtotal_brut - line.price_subtotal) for line in invoice.invoice_line_ids)

            invoice.amount_tax = sum(invoice.mapped('tax_line_ids.amount'))

            invoice.amount_global_discount = sum(
                abs(line.price_unit * line.quantity) for line in invoice.invoice_line_ids.filtered(
                    lambda line: line.product_id in extra_discount))

            invoice.amount_ht = invoice.amount_discount + invoice.amount_untaxed

            invoice.amount_untaxed = sum(
                invoice.mapped('invoice_line_ids.price_subtotal')) + invoice.amount_global_discount

            invoice.amount_without_tax = invoice.amount_without_service - \
                                         invoice.amount_discount - \
                                         invoice.amount_global_discount

            invoice.amount_total = invoice.amount_without_tax + invoice.amount_tax

    @api.multi
    def get_total_amount_text(self, lang='fr'):
        self.ensure_one()
        return num2words.num2words(self.amount_total, lang=lang)

    @api.multi
    def get_picking_id(self):
        self.ensure_one()
        return self.env['stock.picking'].search([('invoice_id', '=', self.id)], limit=1)
=======
    picking_ids = fields.One2many('stock.picking',
                                  'invoice_id',
                                  string='Stock pickings',
                                  compute='compute_picking_ids')

    @api.multi
    def compute_picking_ids(self):
        for invoice in self:
            orders = self.env['sale.order'].search([]).filtered(lambda so: invoice in so.invoice_ids)
            if not orders:
                orders = self.env['purchase.order'].search([]).filtered(lambda po: invoice in po.invoice_ids)

            invoice.picking_ids = orders.mapped('picking_ids').filtered(lambda pick: pick.state != 'cancel')

>>>>>>> master
