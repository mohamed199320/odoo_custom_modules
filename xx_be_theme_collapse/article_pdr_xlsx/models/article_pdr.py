# -*- coding: utf-8 -*-


from odoo import models, fields, api
import pdb

class PartnerXlsx(models.TransientModel):
     _name = 'report.article.prd'
     _inherit = 'report.report_xlsx.abstract'
     _description = 'Article PDR'



     @api.multi
     def lines(self):
          res = []
          vals = {}
          #pdb.set_trace()

          product_objs = self.env['product.product'].search([('categ_id.name', '=', 'PDR'),('active','=',True)])
          for obj in product_objs:
              product_obj = self.env['stock.quant'].search([('product_id.id','=',obj.id),
                                                            ('quantity', '>', 0),
                                                            ('location_id.name','=','PDR')
                                                            ]
                                                           )
              qte = sum(product_obj.mapped('quantity'))


              vals = {
                  'article':obj.name,
                  'code_int':obj.default_code,
                  'code_ext':obj.barcode,
                  'qte': qte
               }

              res.append(vals)

          return res


     def generate_xlsx_report(self, workbook, data, products):

        sheet = workbook.add_worksheet()
        bold = workbook.add_format({'bold': True})

        merge_format = workbook.add_format({
            'bold': 1,
            'border': 1,
            'align': 'center',
            'valign': 'vcenter'})

        merge_format2 = workbook.add_format({
            'border': 1,
            'align': 'center',
            'valign': 'vcenter'})

        merge_format2.set_font_size(9)

        lines = self.lines()
        j=1
        if lines!=False:
                sheet.merge_range(j, 1 , j+1, 4, 'Article PDR', merge_format)
                i=2
                m=j+2
                sheet.write(m, 1, 'Artilce', merge_format2)
                sheet.write(m, 2, 'Code INT', merge_format2)
                sheet.write(m, 3, 'CodeBar', merge_format2)
                sheet.write(m, 4, 'Qte', merge_format2)

                for line in lines:
                    sheet.write(m+1, 1, line.get('article'), merge_format2)
                    sheet.write(m+1, 2, line.get('code_int'), merge_format2)
                    sheet.write(m+1, 3, line.get('code_ext'), merge_format2)
                    sheet.write(m+1, 4, line.get('qte'), merge_format2)
                    m+=1