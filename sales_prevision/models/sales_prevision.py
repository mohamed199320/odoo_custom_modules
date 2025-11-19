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
        ])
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

    prevision_line_ids = fields.One2many(
        'sale.prevision.line',
        'prevision_id',
        string='Lines',
        default=get_default_prevision_lines
    )


class SalesPrevisionLine(models.Model):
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
    prevision_id = fields.Many2one(
        'sale.prevision'
    )


class product_template(models.Model):
    _inherit = "product.template"

    stock_sec = fields.Integer('Stock Sécurité')