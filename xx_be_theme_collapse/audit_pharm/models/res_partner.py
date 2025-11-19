# -*- coding: utf-8 -*-

from odoo import models, api, _


class ResPartner(models.Model):
    _inherit = 'res.partner'

    @api.model
    def get_form_data(self, partner_id=None):
        if partner_id is not None:
            partner = self.env['res.partner'].browse(
                partner_id
            )
            if partner.customer:
                view = self.env.ref(
                    'audit_pharm.audit_wizard_form_view'
                )
                res_model = 'audit.wizard'
            else:
                view = self.env.ref(
                    'base.view_partner_form'
                )
                res_model = 'res.partner'
            return {
                'res_model': res_model,
                'view_id': view.id,
                'name': _('Partner Editing'),
            }
        return False

    @api.multi
    def action_edit_customer(self):
        customer = self[0]
        view = self.env.ref(
            'audit_pharm.audit_wizard_form_view'
        )
        res = {
            'name': _("Modification of product"),
            'type': 'ir.actions.act_window',
            'res_model': 'audit.wizard',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'target': 'new',
            'context': {
                'default_customer_id': customer.id
            }
        }
        return res

    @api.multi
    def write(self, vals):
        if self._context.get('create_log'):
            for partner in self:
                old_values = {}
                for key in vals.keys():
                    old_values[key] = partner.mapped(key)
                self.env['audit.log'].sudo().create({
                    'user_id': self.env.uid,
                    'record_model': 'res.partner',
                    'record_id': partner.id,
                    'note': str(self._context.get('note')),
                    'old_values': str(old_values),
                    'new_values': str(vals),
                    'type': 'partner'
                })
        super(ResPartner, self).write(vals)
