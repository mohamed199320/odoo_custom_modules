# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    @api.multi
    @api.onchange('product_id')
    def product_id_change_discount(self):
        if self.product_id:
            self.discount = self.product_id.discount

    pph = fields.Float(related='product_id.pph', string='P.PH')
    ppa = fields.Float(related='product_id.ppa', string='PPA')
    shp = fields.Float(related='product_id.shp', string='SHP')
    discount = fields.Float(string='Discount')
    life_date = fields.Datetime('Life Date', compute='_compute_life_date')

    @api.depends('product_id')
    @api.onchange('product_id')
    def _compute_life_date(self):
        location_id = self.env['stock.warehouse'].browse(self._context.get('default_warehouse_id')).view_location_id
        for line in self:
            quants = self.env['stock.quant']._gather(line.product_id, location_id)
            line.life_date = quants[len(quants) - 1].lot_id.life_date if quants else False
