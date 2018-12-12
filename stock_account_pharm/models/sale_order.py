# -*- coding: utf-8 -*-

from odoo import models, fields


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    invoice_ids = fields.Many2many(
        "account.invoice",
        "sale_invoice_rel",
        "sale_id",
        "invoice",
        string='Invoices',
        compute="_get_invoiced",
        readonly=True,
        copy=False
    )
