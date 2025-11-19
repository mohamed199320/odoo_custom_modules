# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb

class line_production_production(models.Model):
     _inherit = 'mrp.production'
     done_rebt=fields.Boolean('done rebut', default=False, store=True)

     @api.multi
     def _mvt2(self,move_raw_ids):
         stock_picking_obj = self.env["stock.picking"]
         stock_picking_type_obj = self.env['stock.picking.type'].search(
             [('name', '=', 'Rebuts Prod')],limit=1)
         vals = {
             'picking_type_id': stock_picking_type_obj.id,
             'location_id': stock_picking_type_obj.default_location_src_id.id,
             'location_dest_id': stock_picking_type_obj.default_location_dest_id.id
         }
         picking_operation = stock_picking_obj.sudo().create(vals)
         for piece in move_raw_ids:
             m=sum(piece.manual_move_line_ids.mapped('rebut'))
             if m>0.0:
                 piece.rebut=m
                 stock_move_obj = self.env["stock.move"]
                 vals = {
                     'picking_id': picking_operation.id,
                     'orogin': self.name,
                     'product_id': piece.product_id.id,
                     'product_uom_qty': 0,
                     'quantity_done': 0,
                     'name': piece.product_id.name,
                     'product_uom': piece.product_id.uom_id.id,
                     'location_id': stock_picking_type_obj.default_location_src_id.id,
                     'location_dest_id': stock_picking_type_obj.default_location_dest_id.id
                 }
                 stock_move_obj.create(vals)
                 for  piece2 in piece.manual_move_line_ids:
                     stock_move_line_obj = self.env["stock.move.line"]
                     vals = {'origin': self.name,
                             'picking_id':picking_operation.id,
                             'move_id': stock_move_obj.id,
                             'product_id': piece2.product_id.id,
                             'product_uom_qty': 0,
                             'qty_done': piece2.rebut,
                             'lot_id': piece2.lot_id.id,
                             'display_name': piece2.product_id.name,
                             'product_uom_id': piece2.product_uom_id.id,
                             'location_id': stock_picking_type_obj.default_location_src_id.id,
                             'location_dest_id':  stock_picking_type_obj.default_location_dest_id.id
                             }
                     stock_move_line_obj.create(vals)
         if picking_operation.move_ids_without_package:
             picking_operation.sudo().action_confirm()
             picking_operation.sudo().action_assign()
             picking_operation.sudo().button_validate()
     """
     @api.multi
     def _mvm(self, piece):
         stock_move_obj = self.env["stock.move.line"]
         vals = {'origin': self.name,
                 'product_id': piece.product_id.id,
                 #'product_uom_qty': piece.rebut,
                 'qty_done': piece.rebut,
                 'lot_id': piece.lot_id.id,
                 'display_name': piece.product_id.name,
                 'product_uom_id': piece.product_uom_id.id,
                 'location_id': self.location_src_id.id,
                 'location_dest_id':4
                 }
         mv = stock_move_obj.create(vals)
         mv.sudo()._action_done()

         #mv.sudo().create()
         return True
     """
     @api.one
     def button_mark_done(self):
            if not self.done_rebt:
                 self._mvt2(self.move_raw_ids)
                 self.done_rebt = True
            res = super().button_mark_done()
            return res


class line_production(models.Model):
     _inherit = 'stock.move'

     ecart_qty = fields.Float('Ecart qte',compute="_ecart_qty", store=True)
     rebut = fields.Float('Rebuts Prod', compute="_rebut_prod", store=True)

     @api.one
     @api.depends('move_line_ids')
     def _rebut_prod(self):
         self.rebut=sum(self.move_line_ids.mapped('rebut'))

     @api.one
     @api.depends('quantity_done','product_uom_qty')
     def _ecart_qty(self):
         self.ecart_qty = self.quantity_done-self.product_uom_qty

class line_production_line(models.Model):
     _inherit = 'stock.move.line'

     #ecart_qty = fields.Float('Ecart qte',compute="_ecart_qty", store=True,default=0.0)
     rebut = fields.Float('Rebut Prod',default=0.0)
     origin = fields.Char('Origin')
     cons_total = fields.Float('Consommation total',compute="_constotal", store=True,default=0.0)
     """
     @api.model
     def create(self, vals):
	 if self.id:
         	self.rebut=0
         return super(line_production_line, self).create(vals)
     """
     @api.one
     @api.depends('rebut','qty_done')
     def _constotal(self):
          self.cons_total = self.qty_done + self.rebut


     """
     @api.one
     @api.depends('move_id.ecart_qty')
     def _ecart_qty(self):
         move_line_obj= self.env['stock.move.line'].search([('move_id.id','=',self.move_id.id)])
         try:
          self.ecart_qty = self.move_id.ecart_qty / len(move_line_obj)
         except ZeroDivisionError:
          self.ecart_qty = self.move_id.ecart_qty
     """

