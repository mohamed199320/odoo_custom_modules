# -*- coding: utf-8 -*-

from odoo import models, fields, api
import datetime
import pdb


class picking_track(models.Model):
     _name = 'picking.track'
     _order = 'origin'

     partner_id= fields.Many2one('res.partner','Fournisser')
     picking_id= fields.Many2one('stock.picking','BL')
     origin= fields.Many2one('purchase.order','BC')
     product_id= fields.Many2one('product.product','Article')
     cat_name= fields.Char('Cat')
     location= fields.Char('De')
     destination= fields.Char('A')
     qte_c= fields.Float('Qts commandée',digits=(9, 2))
     qte_r= fields.Float('Qts Reçue',digits=(9, 2))
     date_c= fields.Datetime('Date de commande')
     date_p= fields.Datetime('Date prevue')
     date_r= fields.Datetime('Date de reception')
     note= fields.Char('Note')
     state= fields.Char('State')
     uom_id = fields.Many2one('uom.uom','Unité')
     duration = fields.Integer(string='Durée', group_operator="avg")

     prix = fields.Float('Prix unitaire',digits=(9, 6))
     currency_id = fields.Many2one('res.currency','Devise')
     incoterm_id=fields.Char('incoterm')
     procurement_id= fields.Many2one('internal.procurement.order','Commande App')


class purchase_order_add_note(models.Model):
     _inherit = 'purchase.order'
     note= fields.Char('Note')

     @api.one
     @api.constrains('note')
     def update_note(self):
         for move in self.picking_ids:
             move.insert_to_track()

class picking_picking(models.Model):
     _inherit = 'stock.picking'

     def calcule_duree(self, date_c, date_r):
          format_str = '%d/%m/%Y'  # The format
          if date_r and date_c:
               d1 = date_c.date()
               d2 = date_r.date()
               d = d2 - d1
               return d.days
          else:
               return 0

     def insert_all(self):
         obj_pincking= self.env['stock.picking']
         obj_pincking=obj_pincking.search([('picking_type_id','=',3),('state','in',('assigned','done'))])
         #pdb.set_trace()
         for obj in obj_pincking:
             obj.sudo().insert_to_track2(obj)


     def insert_to_track2(self,obj):
               for move in obj.move_ids_without_package:
                    #order_line=obj.purchase_id.order_line.filtered(lambda product: product.product_id.id == move.product_id.id)
                    order_line=obj.purchase_id.order_line
                    order_line = order_line.search([('product_id.id', '=', move.product_id.id),
                                                    ('order_id.id', '=',obj.purchase_id.id )],limit=1)

                    price = order_line.price_unit
                    if not price >0.0:
                        price = move.product_id.standard_price
                        #pdb.set_trace()


                    #pdb.set_trace()
                    vals = {'partner_id': obj.partner_id.id,
                            'picking_id': obj.id,
                            'origin': obj.purchase_id.id,
                            'product_id': move.product_id.id,
                            'uom_id':move.product_id.uom_id.id,
                            'qte_c': move.product_uom_qty,
                            'qte_r': move.quantity_done if move.location_id.id in (8,9) else move.quantity_done *(-1.0),
                            'date_c':  obj.purchase_id.date_order,
                            'date_p':  obj.purchase_id.date_planned,
                            'date_r': move.date,
                            'cat_name': move.product_id.categ_id.name,
                            'location' : obj.location_id.name,
                            'destination' : obj.location_dest_id.name,
                            'duration':obj.calcule_duree(obj.purchase_id.date_order,move.date),
                            'note': obj.purchase_id.note,
                            'state': move.state,
                            'prix':price,
                            'currency_id': obj.purchase_id.currency_id.id,
                            'incoterm_id':obj.purchase_id.incoterm_id.name,
                            'procurement_id':obj.purchase_id.proc_order_id.id
                            }

                    obj.env.cr.execute( "select id from picking_track  where picking_id={} and  product_id = {}".format(vals['picking_id'],vals['product_id']))
                    picking_track_obj = obj.env.cr.dictfetchall()
                    if not(picking_track_obj):
                       obj_pincking = self.env['picking.track']
                       obj_pincking.sudo().create(vals)

                       #columns = ', '.join(str(x)  for x in vals.keys())
                        #values = ', '.join("'" + str(x) + "'" for x in vals.values())
                        #sql = "INSERT INTO %s ( %s ) VALUES ( %s )" % ('picking_track', columns, values)
                        #pdb.set_trace()
                        #obj.env.cr.execute(sql)

                    else:
                        chaine = "UPDATE picking_track set qte_r = '{}',date_r = '{}', duration = '{}', state='{}',  note='{}',  prix= '{}', cat_name= '{}' where picking_id= '{}'  ".format(
                            vals['qte_r'], vals['date_r'], vals['duration'], vals['state'],vals['note'], vals['prix'], vals['cat_name'], vals['picking_id'])
                        self.env.cr.execute(chaine)



     @api.one
     @api.constrains('state')
     def insert_to_track(self):
          if self.picking_type_id.id == 3  and self.state in ('assigned','done'):
               for move in self.move_ids_without_package:
                    #order_line=self.purchase_id.order_line.filtered(lambda product: product.product_id == move.product_id)
                    order_line=self.purchase_id.order_line
                    order_line = order_line.search([('product_id.id', '=', move.product_id.id),
                                                    ('order_id.id', '=',self.purchase_id.id )],limit=1)
                    vals = {'partner_id': self.partner_id.id,
                            'picking_id': self.id,
                            'origin': self.purchase_id.id,
                            'product_id': move.product_id.id,
                            'uom_id':move.product_id.uom_id.id,
                            'qte_c': move.product_uom_qty,
                            'qte_r': move.quantity_done if move.location_id.id in (8,9) else (move.quantity_done)*-1 ,
                            'cat_name': move.product_id.categ_id.name,
                            'date_c':  self.purchase_id.date_order,
                            'date_p':  self.purchase_id.date_planned,
                            'date_r': move.date,
                            'location': self.location_id.name,
                            'destination': self.location_dest_id.name,
                            'duration':self.calcule_duree(self.purchase_id.date_order,move.date),
                            'note': self.purchase_id.note,
                            'state': move.state,
                            'prix':order_line.price_unit,
                            'currency_id': self.purchase_id.currency_id.id,
                            'incoterm_id':self.purchase_id.incoterm_id.name,
                            'procurement_id':self.purchase_id.proc_order_id.id
                            }

                    self.env.cr.execute( "select id from picking_track  where picking_id={} and  product_id = {}".format(vals['picking_id'],vals['product_id']))
                    picking_track_obj = self.env.cr.dictfetchall()
                    if not(picking_track_obj):
                        #columns = ', '.join(str(x)  for x in vals.keys())
                        #values = ', '.join("'" + str(x) + "'" for x in vals.values())
                        #sql = "INSERT INTO %s ( %s ) VALUES ( %s )" % ('picking_track', columns, values)
                        #pdb.set_trace()
                        #self.env.cr.execute(sql)
                        obj_pincking = self.env['picking.track']
                        obj_pincking.sudo().create(vals)

                    else:
                        chaine = "UPDATE picking_track set qte_r= '{}',date_r= '{}', duration = '{}', state='{}',  note='{}' where picking_id= '{}'  ".format(
                            vals['qte_r'], vals['date_r'], vals['duration'], vals['state'],vals['note'],vals['picking_id'])
                        self.env.cr.execute(chaine)





