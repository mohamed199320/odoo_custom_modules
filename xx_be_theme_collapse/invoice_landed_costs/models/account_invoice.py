from odoo import models, fields, api
from odoo.addons import decimal_precision as dp


class AccountInvoice(models.Model):
    _inherit = 'account.invoice'

    landed_cost_amount = fields.Float('Landed cost', digits=dp.get_precision('Product Price'))

    @api.model
    def create(self, vals_list):
        invoice = super(AccountInvoice, self).create(vals_list)
        if invoice.landed_cost_amount:
            pass
        return invoice
