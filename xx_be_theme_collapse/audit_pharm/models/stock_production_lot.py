# -*- coding: utf-8 -*-

from odoo import models, api, _
from lxml import etree


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.model
    def get_form_data(self, lot_id=None):
        view = self.env.ref(
            'audit_pharm.audit_wizard_form_view'
        )
        res_model = 'audit.wizard'
        return {
            'res_model': res_model,
            'view_id': view.id,
            'name': _('Lot Editing'),
        }

    @api.multi
    def action_edit(self):
        production_lot = self[0]
        view = self.env.ref(
            'audit_pharm.audit_wizard_form_view'
        )
        res = {
            'name': _("Modification of production lot"),
            'type': 'ir.actions.act_window',
            'res_model': 'audit.wizard',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'target': 'new',
            'context': {
                'default_production_lot_id': production_lot.id
            }
        }
        return res

    @api.multi
    def write(self, vals):
        if self._context.get('create_log'):
            for lot in self:
                old_values = {}
                for key in vals.keys():
                    old_values[key] = lot.mapped(key)
                self.env['audit.log'].sudo().create({
                    'user_id': self.env.uid,
                    'record_model': 'stock.production.lot',
                    'record_id': lot.id,
                    'note': str(self._context.get('note')),
                    'old_values': str(old_values),
                    'new_values': str(vals),
                    'type': 'lot'
                })
        super(StockProductionLot, self).write(vals)
