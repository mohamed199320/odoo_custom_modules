# -*- coding: utf-8 -*-

from odoo import fields, models, api
from odoo.addons import decimal_precision as dp
import datetime

class ProductTemplate(models.Model):
    _inherit = 'product.template'

    purchase_unit = fields.Float(
        'Purchase unit',
        digits=dp.get_precision('Product Unit of Measure')
    )
    unit_type = fields.Char(
        'Unit type'
    )
    have_importation_program = fields.Boolean(
        string='Importation program'
    )
    max_to_import = fields.Float(
        'Max to import',
        digits=dp.get_precision('Product Unit of Measure')
    )
    remaining_to_import = fields.Float(
        'Remaining to import',
        digits=dp.get_precision('Product Unit of Measure'),
        compute="compute_remaining_to_import",
        readonly=True
    )
    mines_authorization = fields.Boolean(
        string='Mines authorization'
    )

    @api.multi
    def compute_remaining_to_import(self):
        for template in self.filtered(lambda tmpl: tmpl.have_importation_program):
            sum = 0
            move_ids = self.env['stock.move'].search([
                ('state', '=', 'done'),
                ('location_id.usage', '=', 'supplier'),
                ('product_id.product_tmpl_id', '=', template.id),
            ]).filtered(
                lambda m: m.date.year == datetime.date.today().year
            )
            for move in move_ids:
                sum += template.uom_po_id._compute_quantity(
                    move.quantity_done,
                    move.product_uom,
                    rounding_method='HALF-UP'
                )
            template.remaining_to_import = template.max_to_import - sum
