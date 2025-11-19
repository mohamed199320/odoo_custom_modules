# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb

class line_production_production(models.Model):
     _inherit = 'stock.picking'


     @api.one
     def up_date_suivi_achat(self):
         self.env.cr.execute("DELETE  from suivi_achat ")
         obj_pincking= self.env['stock.picking']
         obj_pincking=obj_pincking.search([('location_dest_id.id','=',8),('state','=','done'),('date_done','>','2024-01-01 00:00:00')])
         for picking in obj_pincking:
            picking._add_achat2()
         obj_pincking= self.env['stock.picking']
         obj_pincking=obj_pincking.search([('location_id.id','=',8),('state','=','done'),('date_done','>','2024-01-01 00:00:00')])
         for picking in obj_pincking:
            picking._add_achat()

     @api.one
     def _add_achat(self):
         obj_suivi = self.env["suivi.achat"]
         for  move in self.move_ids_without_package:
             for lot in move.move_line_ids:
                vals = {     'dci': lot.product_id.product_tmpl_id.dci.id,
                             'code_dci':lot.product_id.product_tmpl_id.dci.code_dci,
                             'product_id': lot.product_id.id,
                             'reference': lot.product_id.default_code,
                             'lot_id': lot.lot_id.id,
                             'life_date': lot.lot_id.life_date,
                             'date_bl': lot.date,
                             'qty_done': lot.qty_done,
                             'customer_id': self.partner_id.id,
                             'picking_id': self.id,
                             'location': self.location_id.id,
                             'destination':self.location_dest_id.id
                             }
                obj_suivi.sudo().create(vals)

     @api.one
     def _add_achat2(self):
         obj_suivi = self.env["suivi.achat"]
         for  move in self.move_ids_without_package:
             for lot in move.move_line_ids:
                vals = {     'dci': lot.product_id.product_tmpl_id.dci.id,
                             'code_dci':lot.product_id.product_tmpl_id.dci.code_dci,
                             'product_id': lot.product_id.id,
                             'reference': lot.product_id.default_code,
                             'lot_id': lot.lot_id.id,
                             'life_date': lot.lot_id.life_date,
                             'date_bl': lot.date,
                             'qty_done': abs(lot.qty_done)*(-1),
                             'customer_id': self.partner_id.id,
                             'picking_id': self.id,
                             'location': self.location_id.id,
                             'destination':self.location_dest_id.id
                             }
                obj_suivi.sudo().create(vals)

     @api.one
     @api.constrains('state')
     def my_button_validate_achats(self):
         if self.state=='done':
             if self.location_dest_id.id==8:
                 self._add_achat2()
             elif self.location_id.id==8:
                self._add_achat()


class stock_suivi(models.Model):
     _name = 'suivi.achat'
     _order = "date_bl desc"

     dci = fields.Many2one('product.dci','DCI')
     code_dci = fields.Char('Code DCI')
     reference = fields.Char('Code Interne')
     product_id = fields.Many2one('product.product','Article')
     lot_id = fields.Many2one('stock.production.lot','Lot')
     life_date = fields.Text('DDP')
     date_bl = fields.Datetime('Date')
     qty_done = fields.Float('Quantité')
     customer_id = fields.Many2one('res.partner','Fournisseur')
     picking_id = fields.Many2one('stock.picking','BL')
     location = fields.Many2one('stock.location','Location')
     destination = fields.Many2one('stock.location','Destination')


