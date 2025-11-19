import os
import barcode
from barcode import Code128
from barcode.writer import ImageWriter
from odoo import api, fields, models

class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    barcode = fields.Binary(string='Barcode Image', readonly=True, copy=False)

    @api.one
    @api.constrains('name')
    def generate_barcode(self):
        if self.name:
            input_text= self.name
            # Generate barcode image
            barcode_image = barcode.generate('Code128', input_text)

            # Save barcode image to field
            self.write({'barcode': barcode_image.getvalue()})

        return True


