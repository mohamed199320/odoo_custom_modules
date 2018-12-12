# -*- coding:utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TenderOrder(models.Model):
    _name = "tender.order"
    _rec_name = 'name'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char("Reference", size=64, required=True, readonly=True,
                       default=lambda self: self.env['ir.sequence'].next_by_code('tender.order'))
    date = fields.Date("Date", required=True)
    procurement_ids = fields.Many2many("internal.procurement.order",
                                       "tender_procurement_rel",
                                       domain=[('state', 'in', ['all_done'])],
                                       string="Procurements")
    purchase_order_ids = fields.Many2many("purchase.order",
                                          "tender_purchase_order_rel",
                                          # domain=[('state', '=', 'draft'), ('proc_order_id', 'in', '')],
                                          string="Purchase Orders")

    valuation_coefficient_ids = fields.One2many('valuation.coefficient',
                                                'tender_order_id',
                                                string='Valuations')

    @api.multi
    def calculate_best_offer(self):
        data = {
            'purchase_order_ids': [order.id for order in self.purchase_order_ids]
        }
        return self.env.ref('purchase_tco.purchase_tco_pdf').report_action([], data=data)

    @api.multi
    def print_orders(self):
        if not self.purchase_order_ids:
            raise UserError(_("No price request is selected !"))
        return self.env.ref('purchase.report_purchase_quotation').report_action(
            docids=[order.id for order in self.purchase_order_ids])


class ValuationCoefficient(models.Model):
    _name = "valuation.coefficient"

    tender_order_id = fields.Many2one('tender.order', 'Tender order')
    valuation_factor_id = fields.Many2one('valuation.factor', 'Factor', required=True)
    coefficient = fields.Integer('coefficient', default=1, required=True)


class ValuationValue(models.Model):
    _name = "valuation.value"

    purchase_order_id = fields.Many2one('purchase.order', 'Purchase order')
    valuation_factor_id = fields.Many2one('valuation.factor', 'Factor', required=True)
    value = fields.Integer('Mark', required=True)


class ValuationFactor(models.Model):
    _name = "valuation.factor"

    name = fields.Char('Name', required=True)

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'name must be unique !'),
    ]

