# -*- coding:utf-8 -*-

from odoo import models, fields, api


class SalePrevision(models.Model):
    _name = "sale.prevision"
    _rec_name = 'fiscal_year_id'

    @api.model
    def get_default_prevision_lines(self):
        product_template_ids = self.env['product.template'].search([
            ('sale_ok', '=', True),
            ('type', '=', 'product')
        ]).filtered(
            lambda product: product.categ_id.type_id == self.env.ref('product_pharm.product_category_type_pf')
        )
        return [
            (0, 0, {
                'product_template_id': product.id,
                'prevision_qty': 0,
            }) for product in product_template_ids
        ]

    fiscal_year_id = fields.Many2one(
        'account.fiscal.year',
        'Fiscal Year',
        required=True
    )

    prevision_line_ids = fields.Many2many(
        'sale.prevision.line',
        string='Lines',
        default=get_default_prevision_lines
    )


class SalesPrevisionLine(models.TransientModel):
    _name = "sale.prevision.line"

    product_template_id = fields.Many2one(
        'product.template',
        'Product',
        required=True
    )
    pharmaceutical_form = fields.Many2one(
        'pharmaceutical.form',
        string='Pharmaceutical form',
        related='product_template_id.pharmaceutical_form',
        readonly=True
    )
    prevision_qty = fields.Integer(
        'Prevision',
        required=True
    )
