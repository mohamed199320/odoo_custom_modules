# -*- coding: utf-8 -*-

from odoo import models, fields, api


class MaterialPlanWizard(models.TransientModel):
    _inherit = 'mrp.plan.wizard'

    @api.model
    def create_planning_wizard(self, lines):
        wizard = self.env['mrp.plan.wizard'].create({
            "planning_time": fields.datetime.now()
        })
        if lines:
            product_tmpl_ids = self.env['mrp.bom'].search([]).mapped('product_tmpl_id').filtered(
                lambda product: product.id in [line.get('product_id') for line in lines]
            )
            product_ids = product_tmpl_ids.mapped('product_variant_ids').filtered(
                lambda product: product.id == max(product.product_tmpl_id.product_variant_ids.ids)
            )

            def get_needed_qty(product_id):
                for line in lines:
                    if line.get('product_id') == product_id:
                        qty = (line.get('product_qty') or 0.0) - (line.get('initial_qty') or 0.0)
                        return qty if qty > 0 else 0.0
                return 0.0

            for product in product_ids:
                self.env['mrp.plan.wizard.line'].create({
                    'product_id': product.id,
                    'product_uom_id': product.uom_id.id,
                    'product_qty': get_needed_qty(product.id),
                    'wizard_id': wizard.id,
                })
        return wizard.id
