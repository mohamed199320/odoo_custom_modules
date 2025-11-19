# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime, timedelta
import logging
_logger = logging.getLogger(__name__)
import pdb

class list_product(models.TransientModel):
     _name = 'alert.life.lot'

     @api.one
     def find_lot_qty(self):
          now = datetime.now()
          now.strftime("%Y-%m-%d %H:%M:%S")
          before30days = datetime.now() + timedelta(days=30)
          before30days.strftime("%Y-%m-%d %H:%M:%S")

          lot_ids = self.env['stock.production.lot'].search([('product_qty','>',0.0),
                                                             ('life_date','>',now),
                                                             ('life_date','<',before30days)])
          msg=''
          lot_ids = lot_ids.sorted(key=lambda r: r.product_id.name)

          if lot_ids:
              for lot in lot_ids:
                   msg=msg+u''+str(lot.product_id.name)+ ': ' +str(lot.name)+ ': '+str(lot.life_date) +' Qte: '+str(lot.product_qty)+'\n'
              self._sendEmail(msg)
          else:
               msg='No product in Alert state'
               self._sendEmail(msg)




     @api.one
     def _sendEmail(self,msg):
          mail_pool = self.env['mail.mail']
          """
          maint_user_ids = self.env['res.users'].search([]).filtered(
               lambda u: u.has_group('product_lot_pharm.quality_assurance_manager'))
          emails = ", ".join(maint_user_ids.mapped("login"))
          """
          emails =u''+str(self.write_uid.login)
          values = {}

          message = msg

          values.update({'subject': 'List of Alert Products for the next 30 days '})
          values.update({'email_to': emails})
          values.update({'body_html': message})
          values.update({'body': 'Lot Alert'})
          msg_id = mail_pool.create(values)
          # pdb.set_trace()
          if msg_id:
               result = msg_id.send([msg_id])
          return True
