# -*- coding: utf-8 -*-

from odoo import models, api, fields, _


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    picking_ids = fields.One2many('stock.picking',
                                  'invoice_id',
                                  string='Stock pickings',
                                  compute='compute_picking_ids')

    @api.multi
    def compute_picking_ids(self):
        for invcoie in self:
            orders = self.env['sale.order'].search([]).filtered(lambda so: invcoie in so.invoice_ids)
            if not orders:
                orders = self.env['purchase.order'].search([]).filtered(lambda po: invcoie in po.invoice_ids)

            invcoie.picking_ids = orders.mapped('picking_ids').filtered(lambda pick: pick.state != 'cancel')

