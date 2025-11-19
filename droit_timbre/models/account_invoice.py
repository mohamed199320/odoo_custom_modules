# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb
class droit_timbre(models.Model):
     _inherit = 'account.invoice'

     droit_timbre = fields.Boolean('Ajouter le Droit Timbre',default=False)
     droit_timbre_amount = fields.Monetary(string='Droit Timbre',store=True, readonly=True,
                                      compute='compute_amount_timbre', track_visibility='always')
     #@api.depends('amount_untaxed','amount_tax','amount_total')

     @api.one
     @api.depends('droit_timbre')
     def compute_amount_timbre(self):
         if self.droit_timbre:
              pdb.set_trace()
              quant_obj = self.env['account.invoice'].search([('id', '=', self.id)])
              self.droit_timbre_amount=self.amount_total*0.01
              sign = self.type in ['in_refund', 'out_refund'] and -1 or 1
              amount_total = self.amount_total + self.droit_timbre_amount
              self.env.cr.execute(f"update  account_invoice set amount_total = {amount_total} where id =  {str(self.id)} ")
              amount_total_company_signed = self.amount_total_company_signed + self.droit_timbre_amount*sign
              self.env.cr.execute(f"update  account_invoice set amount_total_company_signed = {amount_total_company_signed} where id= " + str(self.id))
              amount_total_signed = self.amount_total_signed + self.droit_timbre_amount*sign
              self.env.cr.execute(f"update  amount_total_signed set amount_total = {amount_total_signed} where id= " + str(self.id))

              print()
         else:
              self._compute_amount()