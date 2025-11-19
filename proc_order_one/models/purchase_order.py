# -*- coding: utf-8 -*-

from odoo import models, fields, api

class proc_order_one(models.Model):
     _inherit = 'purchase.order'
     dmd_appro = fields.Many2one('internal.procurement.order','Damande Appro',
                                 domain=[('state','in',('done','all_done'))])

     section = fields.Many2one('hr.department',
                                    string='Section',
                                    store=True,
                                    related='dmd_appro.section')

     @api.one
     def button_confirm(self):
             if self.dmd_appro:
                     self.dmd_appro.make_treated()
             res = super().button_confirm()
             return res

     @api.one
     @api.constrains('dmd_appro')
     def _insert_bc_line(self):
         if self.dmd_appro:
             for a in self.order_line:
                  a.sudo().unlink()
             taxes=self.env['account.tax'].search([('id','=',2)],limit=1)
             #'invoice_line_tax_id': [(6, 0, [x.id for x in line.car_line_tax_id])],
             line_objs = self.env['purchase.order.line']
             vals={}
             for line in self.dmd_appro.order_line:
                 vals = {   'order_id':self.id,
                            'product_id': line.product_id.id,
                            'name': line.description,
                            'product_qty': line.qty_uom,
                            'product_uom': line.product_id.uom_id.id,
                            'price_unit': line.product_id.standard_price,
                            'taxes_id': [(6,0,[x.id for x in  taxes])],
                            'date_planned': line.date_dispo
                 }
                 obj=line_objs.create(vals)


class proc_order_stock_move(models.Model):
    _inherit = 'stock.move'
    partner_dc = fields.Many2one('res.partner', 'Fournisseur',related='group_id.partner_id')