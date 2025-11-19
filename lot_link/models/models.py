# -*- coding: utf-8 -*-

from odoo import models, fields, api
import qrcode
from io import BytesIO


class lot_link(models.Model):
     _inherit = 'stock.production.lot'
     _description = 'link to Lot'
     link = fields.Text('Lien du lot')
     img_qr = fields.Text('QR')

     @api.one
     def generate_qr_code(self):
          product_name='http://10.19.0.149:8069/web#id=-1&action=361&model=stock.production.lot&view_type=form&menu_id=232'
          product_name = product_name.replace('-1',str(self.id))
          self.link = product_name
          qr = qrcode.QRCode(
               version=1,
               error_correction=qrcode.constants.ERROR_CORRECT_H,
               box_size=10,
               border=4,
          )
          qr.add_data(product_name)
          qr.make(fit=True)
          qr_code_image = qr.make_image(fill_color="black", back_color="white")
          qr_code_bytes = BytesIO()
          qr_code_image.save(qr_code_bytes, format="PNG")
          self.img_qr =  qr_code_bytes.getvalue()

     @api.one
     @api.constrains('name')
     def after_create_function(self):
          self.generate_qr_code()



     """
     @api.one
     @api.constrains('name')
     def after_create_function(self):
          link='http://10.19.0.149:8069/web#id=-1&action=361&model=stock.production.lot&view_type=form&menu_id=232'
          link = link.replace('-1',str(self.id))
          self.link = link
     """