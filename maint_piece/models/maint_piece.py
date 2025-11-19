# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import  ValidationError


class maint_piece(models.Model):
    _name = 'maint.piece'
	


    qte_stock = fields.Float(compute='_qte_stock',digits=(10,2),string=' Qte_disponible',store=True,readonly=True)

    use_qty = fields.Float(string='Qte utilisée')

    product = fields.Many2one('product.product',
                               domain="[('categ_id.name', '=', 'PDR')]",
                               string = "Piece"
                               )


    @api.one
    @api.depends('product')
    def _qte_stock(self):
          stock_quant_obj=self.env['stock.quant']
          obj_stock_quant = stock_quant_obj.search([('location_id.name', '=','PDR'),('product_id.id','=',self.product.id)])
          self.qte_stock= sum(obj_stock_quant.mapped('quantity'))
          return True

    """    
    @api.constrains('use_qty','product')
    def _check_quantity_(self):
               if self.use_qty>self.qte_stock:
                    raise ValidationError('Erreur: quantité insuffisante (Quantité utilisée > Quantitié disponible)')
    """