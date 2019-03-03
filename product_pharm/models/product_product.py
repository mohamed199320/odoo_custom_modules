# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.addons import decimal_precision as dp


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
    # display_name = fields.Char(
    #     "Display name",
    #     compute="compute_display_name",
    #     index=True
    # )

    # @api.depends('attribute_value_ids', 'default_code')
    # def compute_display_name(self):
    #     # price_attribute_id = self.env.ref('prodcut_auto_variant.product_attribute_price')
    #     for product in self:
    #         if product.default_code:
    #             # price_attribute_value = product.attribute_value_ids.filtered(
    #             #     lambda value: value.attribute_id == price_attribute_id
    #             # )
    #             price_attribute_value = product.attribute_value_ids[0] if product.attribute_value_ids else None
    #             if price_attribute_value:
    #                 display_name = "[{0}] {1} ({2})".format(
    #                     product.default_code,
    #                     product.name,
    #                     price_attribute_value.name
    #                 )
    #                 product.display_name = display_name
    #                 return
    #         product.display_name = product.name

    # @api.multi
    # def name_get(self):
    #     results = []
    #     for product in self:
    #         name = product.name
    #         if product.default_code:
    #             price_attribute_value = product.attribute_value_ids[0] if product.attribute_value_ids else None
    #             if price_attribute_value:
    #                 name = "[{0}] {1} ({2})".format(
    #                     product.default_code,
    #                     product.name,
    #                     price_attribute_value.name
    #                 )
    #             else:
    #                 name = "[{0}] {1}".format(
    #                     product.default_code,
    #                     product.name,
    #                 )
    #         results.append((product.id, name))
    #     return results