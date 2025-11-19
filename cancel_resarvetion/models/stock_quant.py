# -*- coding: utf-8 -*-
import pdb
from odoo import models, fields, api

class cancel_resarvetion(models.Model):
     _inherit = 'stock.quant'
     maker_id=fields.Many2one('product.maker',related='lot_id.maker_id', string='Fabricant')

     @api.one
     def cancel_no_drop(self):
         if self.reserved_quantity > 0.0:
             self.reserved_quantity = 0

     @api.one
     def cancel_all_no_drop(self):
         quant_obj = self.env['stock.quant'].search([('product_id.id', '=', self.product_id.id),('reserved_quantity','>',0.0)])
         for quant in quant_obj:
              quant.cancel_no_drop()


     @api.one
     def cancel_last_one(self):
         #pdb.set_trace()
         if self.reserved_quantity > 0.0:
             self.reserved_quantity = 0
             a = self.reserved_line_ids[len(self.reserved_line_ids)-1]
             a.sudo().unlink()
                  #self.reserved_line_ids = False
     @api.one
     def cancel_all_one(self):
         #pdb.set_trace()
         if self.reserved_quantity > 0.0:
             self.reserved_quantity = 0
             for a in self.reserved_line_ids:
                  a.sudo().unlink()
                  #self.reserved_line_ids = False

     @api.one
     def cancel_all(self):
         quant_obj = self.env['stock.quant'].search([('product_id.id', '=', self.product_id.id),('reserved_quantity','>',0.0)])
         for quant in quant_obj:
              quant.cancel_all_one()

     def annuler_prod_qty(self):
         quant_obj = self.env['stock.quant'].search([('location_id.id', '=', 38),
                                                     ('reserved_quantity','>',0.0)])
         for quant in quant_obj:
              quant.cancel_no_drop()

"""
class stock_move_inherited(models.Model):
    _inherit = 'stock.move'
    reserved_availability = fields.Float(store=True)
    show_reserved_availability = fields.Boolean(store=True)
"""

class stock_move_line_inherited(models.Model):
    _inherit = 'stock.move.line'
    product_uom_qty = fields.Float(store=True)
    product_qty = fields.Float(store=True)


class mrp_production_cancel_reservation(models.Model):
    _inherit = 'mrp.production'
    #maker_id = fields.Many2one('product.maker', string='Fabricant')

    @api.one
    def cancel_reservation_of(self):
        for move in self.move_raw_ids:
            #self.env.cr.execute("update  stock_move set reserved_availability = 0, show_reserved_availability = 'f' where id= " + str(move.id))
            #move.reserved_availability = 0.0
            #move.show_reserved_availability = False
            for line in move.manual_move_line_ids:
                #pdb.set_trace()
                #line.product_qty=0.0
                #pdb.set_trace()
                self.env.cr.execute("update  stock_move_line set product_uom_qty = 0,product_qty=0 where id= " + str(line.id))

                #line.product_uom_qty=0.0
                #line.sudo().unlink()
        return True

"""
    @api.one
    def cancel_reservation_of2(self):
        for move in self.move_raw_ids:
            pdb.set_trace()
"""
