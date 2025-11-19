# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb
from odoo.exceptions import  ValidationError
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import json
from datetime import timedelta,datetime
import warnings


class lot_alert_action(models.Model):
     _inherit = 'stock.quant'

     def check_alert_date(self):
         date_life=(datetime.now() + timedelta(days=90)).strftime('%Y-%m-%d')
         date_life_now = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
         quants = self.env['stock.quant'].search([('life_date','<',date_life),('life_date','>',date_life_now),('quantity','>=',0.1),
                                                      ('location_id.usage','=','internal')])
         title= 'Alerte expiration des produits: DDP entre ['+date_life_now+ ', '+date_life+']'
         res = []
         vals = {}
         list_product = ''
         if quants:
             for quant in quants:
                 vals= {
                     'Article':str(quant.product_id.name).encode('utf-8'),
                     'Lot':str(quant.lot_id.name),
                     'DDP':str(quant.life_date.strftime('%Y-%m-%d')),
                     'Qte':str(quant.quantity),
                     'Emplacement':str(quant.location_id.name).encode('utf-8')
                 }
                 res.append(str(vals))
             full_list="\n".join(res)
             self.sendEmail2(title,full_list)
         else:
             return True

     def check_date_lemit(self):
         date_life_now = (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
         quants = self.env['stock.quant'].search([('life_date','<',date_life_now),('quantity','>',0.1),
                                                      ('location_id.usage','=','internal'),('location_id.allow_expired_lot_transfer','=',False)])
         title= 'Transfert planifié le : ' +date_life_now
         res = []
         vals = {}
         list_product = ''
         if quants:
             for quant in quants:
                 vals= {
                     'Article':str(quant.product_id.name).encode('utf-8'),
                     'Lot':str(quant.lot_id.name),
                     'DDP':str(quant.life_date.strftime('%Y-%m-%d')),
                     'Qte':str(quant.quantity),
                     'Emplacement':str(quant.location_id.name).encode('utf-8')
                 }
                 res.append(str(vals))
             full_list="\n".join(res)
             self.sendEmail2(title,full_list)
         else:
             return True

     def expired_transfert(self):
         date_life_now = (datetime.now() + timedelta(days=0)).strftime('%Y-%m-%d')
         quants = self.env['stock.quant'].search([('life_date','<',date_life_now),('quantity','>',0.1),
                                                      ('location_id.usage','=','internal'),('location_id.allow_expired_lot_transfer','=',False)])
         title= 'Transfert validé vers PERIME: ' +date_life_now
         res = []
         vals = {}
         list_product = ''
         if quants:
             for quant in quants:
                 quant.expiry_state='expired'
                 vals= {
                     'Article':str(quant.product_id.name).encode('utf-8'),
                     'Lot':str(quant.lot_id.name),
                     'DDP':str(quant.life_date.strftime('%Y-%m-%d')),
                     'Qte':str(quant.quantity),
                     'Emplacement':str(quant.location_id.name).encode('utf-8')
                 }
                 res.append(str(vals))
             full_list="\n".join(res)
             self.sendEmail2(title,full_list)
             self.mvt2(quants,title)
         else:
             return True

     def sendEmail2(self,title,res):
                     try:
                         fromaddr = "odoo.10.labosalem@gmail.com"
                         managers_ids = self.env['res.users'].search([]).filtered(
                             lambda u: u.has_group('lot_alert_action.lot_life_alert_emails_group'))
                         emails = ", ".join(managers_ids.mapped("login"))
                         toaddr = emails.split(',')
                         msg = MIMEMultipart()
                         msg['From'] = fromaddr
                         msg['To'] = emails
                         #", ".join(toaddr)
                         msg['Subject'] =  title
                         body = res
                         msg.attach(MIMEText(body, 'plain'))
                         server = smtplib.SMTP('smtp.gmail.com', 587)
                         server.starttls()
                         server.login(fromaddr, "kzddzurdrjbjcijv")
                         text = msg.as_string()
                         server.sendmail(fromaddr, toaddr, text)
                         server.quit()

                     except:
                        print()

     def mvt2(self,quants,title):
         stock_picking_obj = self.env["stock.picking"]
         stock_picking_type_obj = self.env['stock.picking.type'].search(
             [('name', '=', 'Transfert NCF')],limit=1)
         vals = {
             'picking_type_id': stock_picking_type_obj.id,
             'location_id': stock_picking_type_obj.default_location_src_id.id,
             'location_dest_id': stock_picking_type_obj.default_location_dest_id.id
         }
         picking_operation = stock_picking_obj.sudo().create(vals)
         for quant in quants:
                     quant.cancel_last_one()
                     destination_id = 67

                     stock_move_obj = self.env["stock.move"]
                     vals = {
                         'picking_id': picking_operation.id,
                         'orogin': title,
                         'product_id': quant.product_id.id,
                         'product_uom_qty': 0,
                         'quantity_done': 0,
                         'name': quant.product_id.name,
                         'product_uom': quant.product_id.uom_id.id,
                         'location_id': quant.location_id.id,
                         'location_dest_id': destination_id
                     }
                     stock_move_obj = stock_move_obj.create(vals)

                     stock_move_line_obj = self.env["stock.move.line"]
                     vals = {'origin': title,
                             'picking_id':picking_operation.id,
                             'move_id': stock_move_obj.id,
                             'product_id': quant.product_id.id,
                             'product_uom_qty': 0,
                             'qty_done': quant.quantity,
                             'lot_id': quant.lot_id.id,
                             'display_name': quant.product_id.name,
                             'product_uom_id': quant.product_uom_id.id,
                             'location_id': quant.location_id.id,
                             'location_dest_id':  destination_id
                             }
                     stock_move_line_obj.create(vals)
                     #pdb.set_trace()
         picking_operation.sudo().action_confirm()
         picking_operation.sudo().action_assign()
         picking_operation.sudo().button_validate()