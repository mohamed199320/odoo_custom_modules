# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb
class cancel_tansfert(models.Model):
     _inherit = 'stock.picking'


     def annuler_transfert(self):
         trans_obj = self.env['stock.picking'].search([('picking_type_id.id','not in',(4,64,88,96)),
                                                       ('state','!=','done')])
         for trans in trans_obj:
             for line in trans.move_ids_without_package:
                 for lot in line.move_line_ids:
                     lot.product_uom_qty=0.0
                     lot.state='cancel'
                 line.reserved_availability=0.0
                 line.state='cancel'
             trans.sudo().do_unreserve()
             trans.sudo().action_cancel()

     @api.one
     def annuler_self_id(self):
         trans_obj = self.env['stock.quant'].search([
             ('location_id.usage', '=', 'internal'),
             ('quantity', '>=', 1),
         ],limit=1)
         trans_obj.sudo().cancel_all_all()

         for line in self.move_ids_without_package:
                 for lot in line.move_line_ids:
                     #print(lot.lot_id.name)
                     #lot.sudo().unlink()
                     if lot:
                        self.env.cr.execute("delete from stock_move_line where id= " + str(lot.id))
         self.sudo().do_unreserve()

         for line in self.move_ids_without_package:
             self.env.cr.execute("update stock_move set state='confirmed' where id= " + str(line.id))

         self._compute_show_check_availability()
         self.sudo().do_unreserve()
         return  True


     def annuler_transfert_dlp(self):
         trans_obj = self.env['stock.picking'].search([('state','!=','done')])
         for trans in trans_obj:
             for line in trans.move_ids_without_package:
                 for lot in line.move_line_ids:
                     lot.product_uom_qty=0.0
                     lot.state='cancel'
                 line.reserved_availability=0.0
                 line.state='cancel'
             trans.sudo().do_unreserve()
             trans.sudo().action_cancel()
