# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.exceptions import UserError, AccessDenied


##############################################################################
#   This is the wizard that's check the password before modifying a product  #
##############################################################################


class ProductEditWizard(models.TransientModel):
    _name = 'product.edit.wizard'

    product_id = fields.Many2one(
        'product.template',
        string='Product to be modified',
        readonly=True, required=True
    )
    password = fields.Char(
        string='Your password',
        required=True
    )
    note = fields.Text(
        'Note',
        required=True
    )

    @api.multi
    def action_edit_product(self):
        user = self.env.user
        password = self.password
        try:
            user_id = user.id
            user.sudo(user_id)._check_credentials(password)
            view = self.env.ref('product.product_template_form_view')
            return {
                'name': self.product_id.name,
                'type': 'ir.actions.act_window',
                'res_model': 'product.template',
                'views': [(view.id, 'form')],
                'view_id': view.id,
                'res_id': self.product_id.id,
                'target': 'new',
                'context': {
                    'allow_edit': True
                }
            }
        except AccessDenied:
            raise UserError(_
                            ('Oops ! Incorrect password.')
            )
