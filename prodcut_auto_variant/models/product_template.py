# -*- coding: utf-8 -*-
import itertools

import psycopg2

from odoo import api, models, tools, _
from odoo.exceptions import UserError
from odoo.exceptions import except_orm


class ProductTemplate(models.Model):
    _inherit = "product.template"

    @api.multi
    def create_variant_ids(self):
        context = self.env.context
        if not context.get('from_auto_create'):
            return super(ProductTemplate, self).create_variant_ids()
        Product = self.env["product.product"]

        variants_to_create = []
        variants_to_activate = []
        variants_to_unlink = []

        for tmpl_id in self.with_context(active_test=False):
            variant_alone = tmpl_id.attribute_line_ids.filtered(
                lambda line: line.attribute_id.create_variant == 'always' and len(line.value_ids) == 1).mapped(
                'value_ids')
            for value_id in variant_alone:
                updated_products = tmpl_id.product_variant_ids.filtered(
                    lambda product: value_id.attribute_id not in product.mapped('attribute_value_ids.attribute_id'))
                updated_products.write({
                    'attribute_value_ids': [(4, value_id.id)],
                    'ppa': context.get('ppa'),
                    'pph': context.get('pph'),
                    'shp': context.get('shp')
                })
            if not any(
                    attrib.create_variant == 'dynamic' for attrib in tmpl_id.mapped('attribute_line_ids.attribute_id')):
                all_variants = itertools.product(*(
                    line.value_ids.ids for line in tmpl_id.attribute_line_ids if
                    line.value_ids[:1].attribute_id.create_variant != 'no_variant'
                ))
                existing_variants = {
                    frozenset(variant.attribute_value_ids.filtered(
                        lambda r: r.attribute_id.create_variant != 'no_variant').ids)
                    for variant in tmpl_id.product_variant_ids
                }
                for value_ids in all_variants:
                    value_ids = frozenset(value_ids)
                    if value_ids not in existing_variants:
                        variants_to_create.append({
                            'product_tmpl_id': tmpl_id.id,
                            'attribute_value_ids': [(6, 0, list(value_ids))],
                        })
                        if len(variants_to_create) > 1000:
                            raise UserError(_(
                                'The number of variants to generate is too high. '
                                'You should either not generate variants for each combination or generate them on demand from the sales order. '
                                'To do so, open the form view of attributes and change the mode of *Create Variants*.'))
            valid_value_ids = tmpl_id.mapped('attribute_line_ids.value_ids').filtered(
                lambda v: v.attribute_id.create_variant != 'no_variant'
            )
            valid_attribute_ids = valid_value_ids.mapped('attribute_id')
            for product_id in tmpl_id.product_variant_ids:
                if product_id._has_valid_attributes(valid_attribute_ids, valid_value_ids):
                    if not product_id.active:
                        variants_to_activate.append(product_id)
                else:
                    variants_to_unlink.append(product_id)
        if variants_to_create:
            new_variants = Product.create(variants_to_create)
            new_variants.write({
                'ppa': context.get('ppa'),
                'pph': context.get('pph'),
                'shp': context.get('shp')
            })
        for variant in variants_to_unlink:
            try:
                with self._cr.savepoint(), tools.mute_logger('odoo.sql_db'):
                    variant.unlink()
            except (psycopg2.Error, except_orm):
                variant.write({'active': False})
                pass
        return True
