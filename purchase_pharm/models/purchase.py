# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.addons import decimal_precision as dp
import datetime


class PurchaseOrderLine(models.Model):
    _inherit = 'purchase.order.line'

    # purchase_unit = fields.Float(
    #     'Purchase unit',
    #     digits=dp.get_precision('Product Unit of Measure')
    # )
    # unit_type = fields.Char(
    #     'Unit type'
    # )
    have_importation_program = fields.Boolean(
        string='Importation program',
        related='product_id.have_importation_program'
    )
    max_to_import = fields.Float(
        'Max to import',
        related="product_id.max_to_import",
        digits=dp.get_precision('Product Unit of Measure')
    )
    remaining_to_import = fields.Float(
        'Remaining to import',
        related="product_id.remaining_to_import",
        digits=dp.get_precision('Product Unit of Measure'),
        compute="compute_remaining_to_import",
        readonly=True
    )
    mines_authorization = fields.Boolean(
        string='Mines authorization',
        related = "product_id.mines_authorization",
    )
