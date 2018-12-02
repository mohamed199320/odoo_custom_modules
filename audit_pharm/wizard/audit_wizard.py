# -*- coding: utf-8 -*-

from odoo import fields, models, api, _
from odoo.exceptions import UserError, AccessDenied


class AuditWizard(models.TransientModel):
    _name = 'audit.wizard'

    product_tmpl_id = fields.Many2one(
        'product.template',
        string='Product to be modified',
        readonly=True
    )
    product_id = fields.Many2one(
        'product.product',
        string='Product to be modified',
        readonly=True
    )
    customer_id = fields.Many2one(
        'res.partner',
        string='Customer to be modified',
        readonly=True
    )
    production_lot_id = fields.Many2one(
        'stock.production.lot',
        string='Lot to be modified',
        readonly=True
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
    def check_login(self):
        user = self.env.user
        password = self.password
        try:
            user_id = user.id
            user.sudo(user_id)._check_credentials(password)
        except AccessDenied:
            raise UserError(
                _('Oops ! Incorrect password.')
            )

    @api.multi
    def action_edit_product(self):
        self.check_login()
        view = self.env.ref(
            'product.product_template_form_view'
        )
        return {
            'name': self.product_id.name,
            'type': 'ir.actions.act_window',
            'res_model': 'product.product',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'res_id': self.product_id.id,
            'target': 'new',
            'context': {
                'allow_edit': True,
                'create_log': True,
                'note': self.note
            }
        }

    @api.multi
    def action_edit_product_tmpl(self):
        self.check_login()
        view = self.env.ref(
            'product.product_template_only_form_view'
        )
        return {
            'name': self.product_tmpl_id.name,
            'type': 'ir.actions.act_window',
            'res_model': 'product.template',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'res_id': self.product_tmpl_id.id,
            'target': 'new',
            'context': {
                'allow_edit': True,
                'create_log': True,
                'note': self.note
            }
        }

    @api.multi
    def action_edit_lot(self):
        self.check_login()
        view = self.env.ref(
            'stock.view_production_lot_form'
        )
        return {
            'name': self.production_lot_id.name,
            'type': 'ir.actions.act_window',
            'res_model': 'stock.production.lot',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'res_id': self.production_lot_id.id,
            'target': 'new',
            'context': {
                'allow_edit': True,
                'create_log': True,
                'note': self.note
            }
        }

    @api.multi
    def action_edit_customer(self):
        self.check_login()
        view = self.env.ref(
            'base.view_partner_form'
        )
        return {
            'name': self.customer_id.name,
            'type': 'ir.actions.act_window',
            'res_model': 'res.partner',
            'views': [(view.id, 'form')],
            'view_id': view.id,
            'res_id': self.customer_id.id,
            'target': 'new',
            'context': {
                'allow_edit': True,
                'create_log': True,
                'note': self.note
            }
        }
