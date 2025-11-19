# -*- coding: utf-8 -*-

from odoo import models, fields, api

class back_stat_invoice_aacount(models.Model):
     _inherit = 'account.invoice'

     @api.one
     def cancel_no_drop(self):
         self.state='draft'
