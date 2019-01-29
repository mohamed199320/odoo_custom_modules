# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"


    @api.multi
    @api.onchange('product_id')
    def product_id_change_discount(self):
        if self.product_id:
            self.discount = self.product_id.discount


    pph =  fields.Float(related='product_id.pph', string='P.PH')
    ppa = fields.Float(related='product_id.ppa', string='PPA')
    shp = fields.Float(related='product_id.shp', string='SHP')
    discount = fields.Float(string='Discount')

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4:
