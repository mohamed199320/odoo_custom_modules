# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


class stock_value_product_template(models.Model):
     _inherit = 'product.template'
     cost_t = fields.Float('Cout MT',compute="cost_mt", store=True,default=1)
     new_cost = fields.Float('New cost MT',default=1)

     @api.one
     @api.depends('new_cost')
     def cost_mt(self,):
         self.cost_t = (self.cost_t + self.new_cost)/2.0

class stock_value_product(models.Model):
     _inherit = 'product.product'
     cost_t = fields.Float('Cout MT',compute="cost_mt", store=True,default=1)
     new_cost = fields.Float('New cost MT',default=1)

     @api.one
     @api.depends('new_cost')
     def cost_mt(self,):
         self.cost_t = (self.cost_t + self.new_cost)/2.0


class stock_value_picking(models.Model):
     _inherit = 'stock.picking'

     @api.one
     @api.constrains('state')
     def _valide_price_u(self):
         if self.picking_type_id.id==3 and self.state=='done':
             ppp=[]
             zzz=[]
             for product in self.purchase_id.order_line:
                 if product.product_id.id not in zzz:
                    zzz.append(product.product_id.id)
                    ppp.append(product.price_unit)
                    product.product_id.new_cost=product.price_unit
                    product.product_id.product_tmpl_id.new_cost=product.price_unit


class stock_value_picking_price(models.Model):
    _inherit = 'stock.landed.cost'

    @api.one
    @api.constrains('state')
    def _valide_price_u(self):
        if self.state == 'done':
            cost = 0
            article = []
            qte = []
            i=0
            for cost_obj in self.cost_lines:
                cost=cost+ cost_obj.price_unit
            for bl_obj in self.picking_ids:
                for line in bl_obj.move_ids_without_package:
                    article.append(line.product_id)
                    qte.append(line.quantity_done)
            for product in article:
                product.new_cost= cost/qte[i]
                product.product_tmpl_id.new_cost= cost/qte[i]
                i=i+1




