# -*- coding:utf-8 -*-

from odoo import models, fields, api, _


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
    value = fields.Float('Mark', required=True)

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


class SupplierValuation(models.Model):
    _name = "supplier.valuation"

    partner_id = fields.Many2one(
        'res.partner',
        'Supplier'
    )
    valuation_factor_id = fields.Many2one(
        'valuation.factor',
        'Factor',
        required=True
    )
    global_mark = fields.Float(
        'Mark',
        required=True,
        readonly=True,
        compute='calculate_global_mark'
    )
    mark_ids = fields.One2many(
        'supplier.valuation.mark',
        'supplier_valuation_id',
        string="Marks"
    )

    @api.depends('mark_ids')
    def calculate_global_mark(self):
        for valuation in self:
            values = valuation.mapped('mark_ids.value')
            valuation.global_mark = (sum(values) / len(values)) if values else 0.0


class SupplierValuationMark(models.Model):
    _name = "supplier.valuation.mark"

    supplier_valuation_id = fields.Many2one('supplier.valuation', 'Valuation', required=True)
    value = fields.Integer('Mark', required=True)
    picking_id = fields.Many2one('stock.picking', 'Picking')
    partner_id = fields.Many2one(related="supplier_valuation_id.partner_id", string='Supplier', store=True)
