# -*- coding: utf-8 -*-

from odoo import models, fields, api
import  pdb

class line_production_production(models.Model):
     _inherit = 'stock.picking'


     @api.one
     def up_date_suivi(self):
         self.env.cr.execute("DELETE  from stock_suivi ")
         obj_pincking= self.env['stock.picking']
         obj_pincking=obj_pincking.search([('location_dest_id.id','=',9),('state','=','done'),('date','>','2021-01-01 00:00:00')])
         for picking in obj_pincking:
            picking._add()
         obj_pincking= self.env['stock.picking']
         obj_pincking=obj_pincking.search([('location_id.id','=',9),('state','=','done'),('date','>','2021-01-01 00:00:00')])
         for picking in obj_pincking:
            picking._add2()

     @api.one
     def _add(self):
         obj_suivi = self.env["stock.suivi"]
         for  move in self.move_ids_without_package:
             for lot in move.move_line_ids:
                vals = {     'dci': lot.product_id.product_tmpl_id.dci.id,
                             'code_dci':lot.product_id.product_tmpl_id.dci.code_dci,
                             'product_id': lot.product_id.id,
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
     def _add2(self):
         obj_suivi = self.env["stock.suivi"]
         for  move in self.move_ids_without_package:
             for lot in move.move_line_ids:
                vals = {     'dci': lot.product_id.product_tmpl_id.dci.id,
                             'code_dci':lot.product_id.product_tmpl_id.dci.code_dci,
                             'product_id': lot.product_id.id,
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
     def my_button_validate(self):
         if self.state=='done':
             if self.location_dest_id.id==9:
                 self._add()
             elif self.location_id.id==9:
                self._add2()
     """
     @api.one
     def button_validate(self):
         if self.location_dest_id.id==9:
             self._add()
         elif self.location_id.id==9:
             self._add()
         res = super().button_validate()
         return res
     """

class stock_suivi(models.Model):
     _inherit = 'product.dci'
     code_dci = fields.Char('Code DCI')

class stock_suivi(models.Model):
     _name = 'stock.suivi'
     _order = "date_bl desc"

     dci = fields.Many2one('product.dci','DCI')
     code_dci = fields.Char('Code DCI')
     product_id = fields.Many2one('product.product','Article')
     lot_id = fields.Many2one('stock.production.lot','Lot')
     life_date = fields.Text('DDP')
     date_bl = fields.Datetime('Date')
     qty_done = fields.Float('Quantité')
     customer_id = fields.Many2one('res.partner','Client')
     picking_id = fields.Many2one('stock.picking','BL')
     location = fields.Many2one('stock.location','Location')
     destination = fields.Many2one('stock.location','Destination')


class PartnerXlsx(models.TransientModel):
    _name = 'report.stock.suivi'
    _inherit = 'report.report_xlsx.abstract'
    _description = 'Suivi Stock PF'
    date_debut = fields.Datetime('Date debut', required="True")
    date_fin = fields.Datetime('Date Fin', required="True")

    @api.multi
    def lines(self, date_debut, date_fin):
        res = []
        vals = {}
        # pdb.set_trace()

        product_objs = self.env['stock.suivi'].search([('date_bl', '>=', date_debut),
                                                       ('date_bl', '<=', date_fin)])
        for obj in product_objs:
            product_obj = self.env['stock.quant'].search([('lot_id.id', '=', obj.lot_id.id),
                                                          ('location_id.usage', '=', 'internal'),
                                                          ('location_id.type', '=', 'free')
                                                          ]
                                                         )
            qte_free = sum(product_obj.mapped('quantity'))

            product_obj = self.env['stock.quant'].search([('lot_id.id', '=', obj.lot_id.id),
                                                          ('location_id.usage', '=', 'internal'),
                                                          ('location_id.type', '=', 'quarantine')
                                                          ]
                                                         )
            qte_quarantine = sum(product_obj.mapped('quantity'))

            vals = {
                'date': obj.date_bl.strftime('%d-%m-%y'),
                'code_dci': obj.picking_id.name,
                'dci': obj.dci.name,
                'article': obj.product_id.name,
                'lot': obj.lot_id.name,
                'lot_f': obj.lot_id.ref,
                'ddp': obj.life_date,
                'qte_free': qte_free,
                'qte_quarantine': qte_quarantine,
                'client_qte': obj.qty_done,
                'client': obj.customer_id.name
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
        obj = self.env['report.stock.suivi'].search([('id', '!=', False)])
        obj=obj[len(obj)-1]
        lines = self.lines(obj.date_debut,obj.date_fin)
        j = 1
        if lines != False:
            sheet.merge_range(j, 1, j + 1, 11, 'Suivi PF', merge_format)
            i = 2
            m = j + 2
            sheet.write(m, 1, 'Date', merge_format2)
            sheet.write(m, 2, 'BL', merge_format2)
            sheet.write(m, 3, 'DCI', merge_format2)
            sheet.write(m, 4, 'NOM DE MARQUE', merge_format2)
            sheet.write(m, 5, 'N° Lots F', merge_format2)
            sheet.write(m, 6, 'N° Lots', merge_format2)
            sheet.write(m, 7, 'DDP', merge_format2)
            sheet.write(m, 8, 'QUANTITES EN STOCKS ', merge_format2)
            sheet.write(m, 9, 'STOCKS INSTANCE LNCPP', merge_format2)
            sheet.write(m, 10, 'QUANTITES LIVREES AUX ETABLISSEMENTS DE DISTRIBUTION', merge_format2)
            sheet.write(m, 11, 'ETABLISSEMENT DE DISTRIBUTION  DESTINATAIRE', merge_format2)


            for line in lines:
                sheet.write(m + 1, 1, line.get('date'), merge_format2)
                sheet.write(m + 1, 2, line.get('code_dci'), merge_format2)
                sheet.write(m + 1, 3, line.get('dci'), merge_format2)
                sheet.write(m + 1, 4, line.get('article'), merge_format2)
                sheet.write(m + 1, 5, line.get('lot_f'), merge_format2)
                sheet.write(m + 1, 6, line.get('lot'), merge_format2)
                sheet.write(m + 1, 7, line.get('ddp'), merge_format2)
                sheet.write(m + 1, 8, line.get('qte_free'), merge_format2)
                sheet.write(m + 1, 9, line.get('qte_quarantine'), merge_format2)
                sheet.write(m + 1, 10, line.get('client_qte'), merge_format2)
                sheet.write(m + 1, 11, line.get('client'), merge_format2)
                m += 1
