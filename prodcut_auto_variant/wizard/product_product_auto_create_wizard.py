# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.addons import decimal_precision as dp


class ProductProductAutoCreate(models.TransientModel):
    _name = 'product.product.auto.create'

    product_template_id = fields.Many2one(
        'product.template',
        string='Product',
        required=True
    )
    new_price = fields.Float(
        'New price',
        digits=dp.get_precision('Product Price'),
        required=True
    )
    pph = fields.Float(
        string='PPH', help="Pharmacist price",
        digits=dp.get_precision('Product Price'),
        required=True
    )
    ppa = fields.Float(
        string='P.P.A', help="Public price applied",
        digits=dp.get_precision('Product Price'),
        required=True
    )
    shp = fields.Float(
        string='S.H.P', help="SHP",
        digits=dp.get_precision('Product Price'),
        required=True
    )
    attribute_name = fields.Char('Attribute')

    @api.onchange('product_template_id')
    def on_product_template_change(self):
        max_value = 0
        price_attribute_id = self.env.ref('prodcut_auto_variant.product_attribute_price')
        product_attribute_values = self.env['product.template.attribute.value'] \
            .search([('product_tmpl_id', '=', self.product_template_id.id),
                     ('attribute_id', '=', price_attribute_id.id)])
        for value in product_attribute_values:
            try:
                value_name = int(value.name)
                max_value = max(max_value, value_name)
            except:
                pass
        self.attribute_name = str(max_value + 1).zfill(6)

    @api.model
    def create(self, vals):
        product_template_id = self.env['product.template'].browse(vals['product_template_id'])
        price_attribute_id = self.env.ref('prodcut_auto_variant.product_attribute_price')
        price_attribute_line = self.env['product.template.attribute.line'] \
            .search([('attribute_id', '=', price_attribute_id.id),
                     ('product_tmpl_id', '=', product_template_id.id)])
        price_extra = vals['new_price'] - product_template_id.list_price
        attribute_value = self.env['product.attribute.value'].search([('name', '=', vals['attribute_name']),
                                                                      ('attribute_id', '=', price_attribute_id.id)])
        if not attribute_value:
            attribute_value = self.env['product.attribute.value'].create({
                'name': vals['attribute_name'],
                'attribute_id': price_attribute_id.id,
                'price_extra': price_extra,
            })
        if not price_attribute_line:
            price_attribute_line = self.env['product.template.attribute.line'].create({
                'attribute_id': price_attribute_id.id,
                'product_tmpl_id': vals['product_template_id'],
            })
        price_attribute_id.value_ids = [(4, attribute_value.id)]
        price_attribute_line.value_ids = [(4, attribute_value.id)]
        price_attribute_line.mapped('product_template_value_ids') \
            .filtered(lambda self: self.name == vals['attribute_name']) \
            .price_extra = price_extra

        context = {
            'from_auto_create': True,
            'ppa': vals['ppa'],
            'pph': vals['pph'],
            'shp': vals['shp'],
        }

        product_template_id.with_context(context).create_variant_ids()

        product_template_id.mapped('product_variant_ids').write({
            'active': False
        })

        return super(ProductProductAutoCreate, self).create(vals)
