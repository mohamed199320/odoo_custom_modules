# -*- coding:utf-8 -*-

from odoo import models, fields, _


class ValuationCoefficient(models.Model):
    _name = "valuation.coefficient"

    tender_order_id = fields.Many2one('tender.order', 'Tender order')
    valuation_factor_id = fields.Many2one('valuation.factor', 'Factor', required=True)
    coefficient = fields.Integer('coefficient', default=1, required=True)

    _sql_constraints = [
        ('value_tender_uniq', 'unique(tender_order_id, valuation_factor_id)',
         _('Factor valuation must be unique per tender order!')),
    ]


class ValuationValue(models.Model):
    _name = "valuation.value"

    purchase_order_id = fields.Many2one('purchase.order', 'Purchase order')
    partner_id = fields.Many2one('res.partner', 'Supplier')
    valuation_factor_id = fields.Many2one('valuation.factor', 'Factor', required=True)
    value = fields.Integer('Mark', required=True)

    _sql_constraints = [
        ('value_purchase_uniq', 'unique(purchase_order_id, valuation_factor_id)',
         _('Factor valuation must be unique per purchase order!')),
    ]


class ValuationFactor(models.Model):
    _name = "valuation.factor"

    name = fields.Char('Name', required=True)

    _sql_constraints = [
        ('name_uniq', 'unique(name)', _('Factor name must be unique !')),
    ]
