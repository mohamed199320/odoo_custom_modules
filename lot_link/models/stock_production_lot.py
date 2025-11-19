# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb
import qrcode
import base64
from io import BytesIO


class lot_link(models.Model):
    _inherit = 'stock.production.lot'
    _description = 'link to Lot'
    link = fields.Text('Lien du lot')
    qr_code = fields.Binary("QR Code", attachment=True, store=True)


    @api.one
    @api.constrains('name')
    def generate_qr_code(self):
         link = 'http://10.19.0.149:8069/web#id=-1&action=361&model=stock.production.lot&view_type=form&menu_id=232'
         link = link.replace('-1', str(self.id))
         self.link = link

         qr = qrcode.QRCode(
             version=1,
             error_correction=qrcode.constants.ERROR_CORRECT_L,
             box_size=10,
             border=4,
         )
         qr.add_data(link)
         qr.make(fit=True)
         img = qr.make_image()
         temp = BytesIO()
         img.save(temp, format="PNG")
         qr_image = base64.b64encode(temp.getvalue())
         self.qr_code = qr_image
