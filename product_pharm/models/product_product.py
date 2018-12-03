# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.addons import decimal_precision as dp

class ProductEditWizard(models.Model):
    _name = 'product.edit.wizard'

class ProductProduct(models.Model):
    _inherit = 'product.product'

    pph = fields.Float(
        string='PPH', help="Pharmacist price",
        track_visibility='always',
        digits=dp.get_precision('Product Price')
    )
    ppa = fields.Float(
        string='P.P.A', help="Public price applied",
        track_visibility='always',
        digits=dp.get_precision('Product Price')
    )
    shp = fields.Float(
        string='S.H.P', help="SHP",
        track_visibility='always',
        digits=dp.get_precision('Product Price')
    )
    packing = fields.Integer(
        string='Packing'
    )
    palletization = fields.Integer(
        string='Palletization'
    )

    @api.model
    def create(self, values):
        product = super(ProductProduct, self).create(
            values
        )
        product.update({
            'active': False
        })
        return product
