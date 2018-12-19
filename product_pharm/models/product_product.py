# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.addons import decimal_precision as dp

<<<<<<< HEAD
class ProductEditWizard(models.Model):
    _name = 'product.edit.wizard'
=======
>>>>>>> 17a23e7eaf667fb1862a02fd44f4c53bdedba27e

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
    display_name = fields.Char(
        "Display name",
        compute="compute_display_name",
        index=True
    )

    @api.model
    def create(self, values):
        record = super(ProductProduct, self).create(
            values
        )
        record.update({
            'active': False
        })
        return record

    @api.depends('attribute_value_ids', 'default_code')
    def compute_display_name(self):
        price_attribute_id = self.env.ref('prodcut_auto_variant.product_attribute_price')
        for product in self:
            if product.product_code:
                price_attribute_value = product.attribute_value_ids.filtered(
                    lambda value: value.attribute_id == price_attribute_id
                )
                if price_attribute_value:
                    display_name = "[{0}] {1} ({2})".format(
                        product.product_code,
                        product.name,
                        price_attribute_value.name
                    )
                    product.display_name = display_name
                    return
            product.display_name = product.name
