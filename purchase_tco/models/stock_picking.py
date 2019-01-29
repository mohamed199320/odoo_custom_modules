# -*- coding:utf-8 -*-
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class StockPicking(models.Model):
    _inherit = "stock.picking"

    supplier_valuation = fields.Float('Supplier Valuation', related='partner_id.supplier_valuation')
    operation_type_code = fields.Selection(related='picking_type_id.code')

    @api.multi
    def action_valuate_supplier(self):
        if self in self.partner_id.mapped('valuation_ids.mark_ids.picking_id'):
            raise UserError(
                _("This reception is already valuated.")
            )
        wizard_form = self.env.ref('purchase_tco.supplier_valuation_wizard_form_view')
        return {
            'name': _('Supplier valuation'),
            'type': 'ir.actions.act_window',
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'supplier.valuation.wizard',
            'views': [(wizard_form.id, 'form')],
            'view_id': wizard_form.id,
            'target': 'new',
            'context': {
                'default_partner_id': self.partner_id.id,
                'default_picking_id': self.id,
            }
        }
