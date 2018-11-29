# -*- coding: utf-8 -*-
from odoo import models, fields, api
from odoo.addons import decimal_precision as dp


class StockValuationLine(models.TransientModel):
    _name = 'stock_valuation.stock_valuation_line'

    def get_default_currency(self):
        return self.env.user.company_id.currency_id

    product_id = fields.Many2one('product.product', "Product")
    beginning_qty = fields.Float("Beginning")
    ending_qty = fields.Float("Ending", compute="calculate_ending_qty")
    received_qty = fields.Float("Received")
    sale_qty = fields.Float("Sales")
    internal_qty = fields.Float("Internal")
    internal_qty_in = fields.Float("Internal (IN)")
    internal_qty_out = fields.Float("Internal (OUT)")
    adjustment_qty = fields.Float("Adjustment")
    total_value = fields.Float("Total Value", compute="calculate_total_value")
    stock_valuation_id = fields.Many2one('stock_valuation.stock_valuation_wizard', "Stock valuation id")
    company_id = fields.Many2one("res.company", "Company", related="product_id.company_id")
    currency_id = fields.Many2one("res.currency", default=get_default_currency)
    cost = fields.Float("Cost", digits=dp.get_precision('Account'))


    @api.depends('ending_qty', 'cost')
    def calculate_total_value(self):
        for line in self:
            line.total_value = line.ending_qty * line.cost

    @api.depends('received_qty', 'sale_qty', 'beginning_qty', 'adjustment_qty', 'internal_qty')
    def calculate_ending_qty(self):
        for line in self:
            line.ending_qty = line.received_qty + line.sale_qty + line.beginning_qty \
                              + line.adjustment_qty + line.internal_qty
