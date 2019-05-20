# -*- coding: utf-8 -*-
import logging

from odoo import models

_logger = logging.getLogger(__name__)


class MRPProduction(models.Model):
    _inherit = 'mrp.production'

    def _get_bom_exploded(self, src_uom, qty, bom, properties=None):
        factor = src_uom._compute_quantity(qty, bom.product_uom_id)
        res = bom.explode(
            self.product_id, factor / bom.product_qty
        )[1]
        return [
            {
              'product_id': line[0].product_id,
              'product_uom_id': line[0].product_uom_id,
              'product_qty': line[1]['qty'],
            } for line in res
        ]

    def _get_ingredients_recursive(self, ilist, properties=None, ingredients=None, production_list=None):
        bom_obj = self.env['mrp.bom']
        uom_obj = self.env['uom.uom']

        ingredients = ingredients or {}
        production_list = production_list or {}
        properties = properties or []
        for line in ilist:
            product = line['product_id']
            bom = bom_obj.search([
                '|',
                ('product_tmpl_id', '=', product.product_tmpl_id.id),
                ('product_id', '=', product.id)
            ])
            qty = self.env['uom.uom'].browse(line['product_uom_id'].id)._compute_quantity(line['product_qty'], product.uom_id)
            if bom:
                # There should only be a single BOM
                if len(bom.ids) > 1:
                    if product in ingredients:
                        ingredients[product] += qty
                    else:
                        ingredients[product] = qty
                    _logger.debug(
                        "More than one Bill of Material found, so we do not care about it by now and count it as a needed ingredient!")
                else:
                    if bom.type == 'normal':
                        if product in production_list:
                            production_list[product] += qty
                        else:
                            production_list[product] = qty

                    res = self._get_bom_exploded(
                        uom_obj.browse(line['product_uom_id'].id),
                        line['product_qty'],
                        bom,
                        properties=properties
                    )
                    if res:
                        ingredients, production_list = self._get_ingredients_recursive(
                            res, ingredients=ingredients, production_list=production_list
                        )
                    else:
                        _logger.info("No ingredients found!")
            else:
                if product in ingredients:
                    ingredients[product] += qty
                else:
                    ingredients[product] = qty
        return ingredients, production_list

    def get_mrp_planned_list(self, product, product_qty, product_uom_id, purchase_list=None, production_list=None):
        bom_obj = self.env['mrp.bom']
        prod_obj = self.env['mrp.production']
        purchase_list = purchase_list or {}
        production_list = production_list or {}
        bom = bom_obj.search([
            '|',
            ('product_tmpl_id', '=', product.product_tmpl_id.id),
            ('product_id', '=', product.id)
        ])
        uom_id = self.env['uom.uom'].browse(product_uom_id)
        qty = uom_id._compute_quantity(product_qty, product.uom_id)
        if bom:
            bom = bom[0]
            # We assume that there should be only one BoM per product as we do not handle a choice of BoM during the calculation
            if len(bom.ids) > 1:
                if product in purchase_list:
                    purchase_list[product] += qty
                else:
                    purchase_list[product] = qty

                _logger.debug(
                    "More than one Bill of Material found, so we do not care about it by now and count it as a needed ingredient!")
            else:
                if bom.type == 'normal':
                    if product in production_list:
                        production_list[product] += qty
                    else:
                        production_list[product] = qty

                res = prod_obj._get_bom_exploded(
                    uom_id, product_qty, bom
                )
                if res:
                    purchase_list, production_list = prod_obj._get_ingredients_recursive(
                        res, ingredients=purchase_list, production_list=production_list
                    )
                else:
                    _logger.info("No ingredients found!")
        else:
            if product in purchase_list:
                purchase_list[product] += qty
            else:
                purchase_list[product] = qty

        return purchase_list, production_list
