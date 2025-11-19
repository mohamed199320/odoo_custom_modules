# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


"""
class inventaire_wizard(models.TransientModel):


     _name = 'lss.inventaire'
     _description='Inventaire'

     @api.model
     def get_get_emp(self):
          return self.env['stock.location'].search( [('usage', '=','internal')] ).ids

     emplacement_ids = fields.Many2many(
          'stock.location',
          'inventaire_emplacement',
          'inv_id',
          'location_id',
          string='Emplacements',
          default=get_get_emp
          )

     @api.model
     def get_pro(self):
          return self.env['product.product'].search([('type','=','product')]).ids
          
     article_ids = fields.Many2many(
          'product.product',
          'inevtaire_product',
          'inv_id',
          'product_id',
          string='Articles',
          default = get_pro
     )
     


"""


class PartnerXlsx(models.TransientModel):
     _name = 'report.lss.inventaire'
     _inherit = 'report.report_xlsx.abstract'
     _description = 'Inventaire XLSX'


     @api.multi
     def lines(self):
          res=[]
          emplacement=self.env['stock.location'].search([('usage', '=','internal')])
          for emp in emplacement:
              self.env.cr.execute(
                  " select DISTINCT lot_id "
                  " from stock_quant "
                  " where  lot_id >0 and location_id =  " + str(emp.id))
              data = self.env.cr.dictfetchall()
              #pdb.set_trace()
              for line in data:
                  s=0
                  quant_lot = self.env['stock.quant'].search([ ('location_id.id', '=', emp.id),('quantity','>',0.0),('lot_id.id','=',int(line['lot_id']))])
                  if quant_lot:
                      for i in quant_lot:
                          s=s+i.quantity
                      vals = {
                          'Article': quant_lot[0].product_id.name,
                          'Emplacement': quant_lot[0].location_id.name,
                          'Lot': quant_lot[0].lot_id.name,
                          'Lot_F': quant_lot[0].lot_id.ref,
                          'QTe': s,
                      }
                      res.append(vals)
          return res


     def generate_xlsx_report(self, workbook, data, products):
        lines = self.lines()
        sheet = workbook.add_worksheet()
        bold = workbook.add_format({'bold': True})
        sheet.write(0, 0, 'Article', bold)
        sheet.write(0, 1, 'Emplacement', bold)
        sheet.write(0, 2, 'Lot', bold)
        sheet.write(0, 3, 'Lot_F', bold)
        sheet.write(0, 4, 'Qte', bold)
        i=1
        for line in lines:
             sheet.write(i, 0, line.get('Article'), bold)
             sheet.write(i, 1, line.get('Emplacement'), bold)
             sheet.write(i, 2, line.get('Lot'), bold)
             sheet.write(i, 3, line.get('Lot_F'), bold)
             sheet.write(i, 4, line.get('QTe'), bold)
             i+=1
