# -*- coding: utf-8 -*-

from odoo import models, api, _


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    @api.model
    def get_form_data(self, product_id=None):
        view = self.env.ref(
            'audit_pharm.audit_wizard_form_view'
        )
        res_model = 'audit.wizard'
        return {
            'res_model': res_model,
            'view_id': view.id,
            'name': _('Product Editing'),
        }

    @api.multi
    def write(self, vals):
        if self._context.get('create_log'):
            for product in self:
                old_values = {}
                for key in vals.keys():
                    old_values[key] = product.mapped(key)
                self.env['audit.log'].sudo().create({
                    'user_id': self.env.uid,
                    'record_model': 'product.template',
                    'record_id': product.id,
                    'note': str(self._context.get('note')),
                    'old_values': str(old_values),
                    'new_values': str(vals),
                    'type': 'product'
                })
        super(ProductTemplate, self).write(vals)
