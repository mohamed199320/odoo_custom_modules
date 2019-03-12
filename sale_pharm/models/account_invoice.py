# -*- coding: utf-8 -*-

from odoo import models, api, _


class AccountInvoice(models.Model):
    _inherit = "account.invoice"

    @api.multi
    def action_invoice_cancel(self):
        sale_order_id = self.env['sale.order'].search([('name', '=', self.origin)])
        super(AccountInvoice, self).action_invoice_cancel()
        if len(self) == 1 or self.type == 'out_invoice' or len(sale_order_id) == 1:
            return {
                'name': _('Invoice Canceling'),
                'view_mode': 'form',
                'res_model': 'invoice.cancel.wizard',
                'view_id': False,
                'views': [
                    (self.env.ref('sale_pharm.invoice_cancel_wizard_form').id, 'form'),
                ],
                'target': 'new',
                'type': 'ir.actions.act_window',
                'context': {
                    'default_invoice_id': self.id,
                    'default_sale_order_id': sale_order_id.id,
                }
            }
