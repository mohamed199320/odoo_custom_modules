# -*- coding: utf-8 -*-

from odoo import models, fields, api
from num2words import num2words


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'
    total_in_words = fields.Char(string='Total en lettres', compute='_compute_total_in_words')
    total_n = fields.Integer(string='Total naturel', compute='_compute_total_in_words')
    total_d = fields.Integer(string='Total decimal', compute='_compute_total_in_words')


    @api.depends('amount_total')
    def _compute_total_in_words(self):
        for invoice in self:
            lang = 'fr'
            number_str = str(invoice.amount_total)
            integer_part, decimal_part = number_str.split('.')
            invoice.total_n = int(integer_part)
            invoice.total_d = int(decimal_part)
            if invoice.total_d<10 and len(decimal_part)<2 :
                invoice.total_d = invoice.total_d * 10
            integer_words = num2words(invoice.total_n, lang=lang)
            fractional_words = num2words(invoice.total_d, lang=lang)
            invoice.total_in_words = f"{integer_words} dinars et  {fractional_words} centimes"
