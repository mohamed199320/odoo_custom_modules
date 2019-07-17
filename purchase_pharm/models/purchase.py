# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.addons import decimal_precision as dp
from odoo.exceptions import UserError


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
        related="product_id.mines_authorization",
    )


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    @api.onchange('order_line')
    def _importation_prgrm_check(self):
        for product in self.order_line.mapped('product_id'):
            total_qty = sum(self.order_line.filtered(lambda l: l.product_id == product).mapped('product_qty'))
            if product.have_importation_program and 0 < product.max_to_import and product.remaining_to_import < total_qty:
                raise UserError(_(
                    'You have completed the maximum quantity to import for this product %s.%s') % (
                    product.name, (_("You can only import %s %s for this product.") % (
                        str(product.remaining_to_import), product.uom_po_id.name
                    )) if product.remaining_to_import > 0 else ''
                ))
