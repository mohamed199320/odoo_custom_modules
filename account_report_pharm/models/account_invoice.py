# -*- coding: utf-8 -*-
import num2words

from odoo import models, api


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    @api.multi
    def get_total_amount_text(self, lang='fr'):
        self.ensure_one()
        return num2words.num2words(self.amount_total, lang=lang)

    @api.multi
    def get_picking_id(self):
        self.ensure_one()
        return self.env['stock.picking'].search([('invoice_id', '=', self.id)], limit=1)

    @api.multi
    def get_total_discount(self):
        self.ensure_one()
        return sum(self.mapped('invoice_line_ids.discount'))
