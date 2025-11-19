# -*- coding: utf-8 -*-

from odoo import models, fields, api

class change_nomenclature(models.Model):
     _inherit = 'mrp.bom'
     activity_user_id = fields.Many2one('res.users',string='Last User',
                                        default=lambda self: self.env['res.users'].search([('id', '=', 2)])
                                        )

     @api.multi
     def write(self, values):
         campus_write = super(change_nomenclature, self).write(values)
         self._sendEmail()
         return campus_write

     @api.one
     def _sendEmail(self):
          mail_pool = self.env['mail.mail']
          maint_user_ids = self.env['res.users'].search([]).filtered(
               lambda u: u.has_group('product_lot_pharm.quality_assurance_manager'))
          emails = ", ".join(maint_user_ids.mapped("login"))
          values = {}

          product = u'' + str(self.product_id.name)
          message = u''+str(self.write_uid.name)+' has changed the Nomenclature of product ' + str(product) + '\n Date: '+str(self.write_date)

          values.update({'subject': 'Nomenclature of product ' + str(product) + ' has changed'})
          values.update({'email_to': emails})
          values.update({'body_html': message})
          values.update({'body': 'Lot Alert'})
          msg_id = mail_pool.create(values)
          # pdb.set_trace()
          if msg_id:
               result = msg_id.send([msg_id])
          return True

