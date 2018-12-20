# -*- coding:utf-8 -*-
from odoo import models, fields, api


class Partner(models.Model):
    _inherit = "res.partner"

    valuation_ids = fields.One2many(
        'supplier.valuation',
        'partner_id',
        'Valuations'
    )

    supplier_valuation = fields.Float('Valuation', compute='calculate_supplier_valuation')

    @api.depends('valuation_ids')
    def calculate_supplier_valuation(self):
        for supplier in self.filtered(lambda partner: partner.supplier):
            values = supplier.valuation_ids.mapped('global_mark')
            supplier.supplier_valuation = float('%.2f' % (sum(values) / len(values))) if values else 0.0
