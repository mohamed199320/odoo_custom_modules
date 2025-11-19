# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb

class PartnerXlsx(models.TransientModel):
    _name = 'report.stock.bl.v2'
    _inherit = 'report.report_xlsx.abstract'

    date_debut = fields.Datetime('Date debut', required="True")
    date_fin = fields.Datetime('Date Fin', required="True")
    #product_objs = fields.Many2many('product.template',string="Article(s)")
    #product_objs = fields.Many2one('product.category',string="Categorie")
    @api.multi
    def lines(self, date_debut, date_fin):
        line = []
        vals = {}
        product_objs = self.env['product.product'].search([('type', '=','product'),
                                                            ('categ_id.name','!=','PDR')])

        product_objs = product_objs.sorted(key=lambda r: r.name)

        for product in product_objs:
            #product_id = self.env['product.product'].search([('product_tmpl_id.id', '=', product.id)])
            quants2 = self.env['stock.move'].search([('product_id.id', '=', product.id), ('state', '=', 'done'),
                                                    ('date', '<', date_debut)])

            quants3 = self.env['stock.move'].search([('product_id.id', '=', product.id), ('state', '=', 'done'),
                                                     ('date', '<', date_fin)])

            debut_1 = quants2.filtered(lambda quant: quant.location_dest_id.usage =='internal' and
                                                     quant.location_id.usage != 'internal')#ok
            debut_2 = quants2.filtered(lambda quant: quant.location_dest_id.usage !='internal'and
                                                     quant.location_id.usage in ('internal','view') )#ok



            debut_1 =sum(float(x) for x in debut_1.mapped('quantity_done'))#ok
            debut_2 =sum(float(x) for x in debut_2.mapped('quantity_done'))#ok

            fin_1 = quants3.filtered(lambda quant: quant.location_dest_id.usage =='internal' and quant.location_id.usage != 'internal')#ok
            fin_2 = quants3.filtered(lambda quant: quant.location_dest_id.usage !='internal' and
                                                   quant.location_id.usage in ('internal','view'))#ok

            fin_1 =sum(float(x) for x in  fin_1.mapped('quantity_done'))#ok
            fin_2 =sum(float(x) for x in  fin_2.mapped('quantity_done'))#ok


            qte_debut=debut_1-debut_2
            qte_fin=fin_1-fin_2





            fabrication_obj = self.env['mrp.production'].search([('product_id.id', '=', product.id), ('state', '=', 'done'),
                                                       ('date_finished', '>=', date_debut),
                                                       ('date_finished', '<=', date_fin)])
            fabrication_obj = sum(fabrication_obj.mapped('real_produced_qty'))

            quants = self.env['stock.move'].search([('product_id.id', '=', product.id), ('state', '=', 'done'),
                                                    ('date', '>=', date_debut), ('date', '<=', date_fin)])
            reception_obj = quants.filtered(lambda quant: quant.location_id.id == 8)#ok
            inventaire_plus_obj = quants.filtered(lambda quant: quant.location_id.id == 5)#ok
            retour_client_obj = quants.filtered(lambda quant: quant.location_id.id == 9)#ok
            non_conf_retour = quants.filtered(lambda quant: quant.location_id.id in (72,73,74,75,76))#ok
            consommation_labo_retour = quants.filtered(lambda quant: quant.location_id.id in (59,77,79))#ok
            retour_perime = quants.filtered(lambda quant: quant.location_id.id in (84,85,86))#ok
            retour_rebut = quants.filtered(lambda quant: quant.location_id.id ==4 )#ok

            consommation_obj = quants.filtered(lambda quant: quant.location_dest_id.id == 7)
            consommation_labo_dev_obj = quants.filtered(lambda quant: quant.location_dest_id.id in(59,77,79))
            inventaire_moins_obj = quants.filtered(lambda quant: quant.location_dest_id.id == 5)
            retour_fournisseur_obj = quants.filtered(lambda quant: quant.location_dest_id.id == 8)
            vente_obj = quants.filtered(lambda quant: quant.location_dest_id.id == 9)
            non_conf_obj = quants.filtered(lambda quant: quant.location_dest_id.id in (72,73,74,75,76))
            perime_obj = quants.filtered(lambda quant: quant.location_dest_id.id in (84,85,86))
            rebut_obj = quants.filtered(lambda quant: quant.location_dest_id.id == 4 )

            reception_obj = float(sum(reception_obj.mapped('quantity_done')))#ok
            inventaire_plus_obj = float(sum(inventaire_plus_obj.mapped('quantity_done')))
            retour_client_obj = float(sum(retour_client_obj.mapped('quantity_done')))
            non_conf_retour = float(sum(non_conf_retour.mapped('quantity_done')))
            consommation_labo_retour = float(sum(consommation_labo_retour.mapped('quantity_done')))
            retour_perime = float(sum(retour_perime.mapped('quantity_done')))
            retour_rebut = float(sum(retour_rebut.mapped('quantity_done')))

            consommation_obj = float(sum(consommation_obj.mapped('quantity_done')))*-1.0
            consommation_labo_dev_obj = float(sum(consommation_labo_dev_obj.mapped('quantity_done')))*-1.0
            inventaire_moins_obj = float(sum(inventaire_moins_obj.mapped('quantity_done')))*-1.0
            retour_fournisseur_obj = float(sum(retour_fournisseur_obj.mapped('quantity_done')))*-1.0
            vente_obj = float(sum(vente_obj.mapped('quantity_done')))*-1.0
            non_conf_obj = float(sum(non_conf_obj.mapped('quantity_done')))*-1.0
            perime_obj = float(sum(perime_obj.mapped('quantity_done')))*-1.0
            rebut_obj = float(sum(rebut_obj.mapped('quantity_done')))*-1.0

            vals = {
                'product': '['+str(product.default_code)+'] '+str(product.name),
                'categ': str(product.categ_id.name),
                'stock_initial': qte_debut,
                'stock_final': qte_fin,
                'reception': reception_obj,
                'fabrication': fabrication_obj,
                'inventaire_plus': inventaire_plus_obj,
                'retour_client': retour_client_obj,
                'ncf_retour': non_conf_retour,
                'consommation_retour': consommation_labo_retour,
                'retour_perime': retour_perime,
                'retour_rebut': retour_rebut,

                'consommation': consommation_obj,
                'consommation_labo': consommation_labo_dev_obj,
                'inventaire_moins': inventaire_moins_obj,
                'retour_fournisseur': retour_fournisseur_obj,
                'vente': vente_obj,
                'ncf': non_conf_obj,
                'perime': perime_obj,
                'rebut': rebut_obj,

            }
            #pdb.set_trace()
            line.append(vals)

        return line

    def generate_xlsx_report(self, workbook, data, partners):

        obj = self.env['report.stock.bl.v2'].search([('id', '!=', False)])
        obj=obj[len(obj)-1]
        lines = self.lines(obj.date_debut,obj.date_fin)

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


        #pdb.set_trace()

        j=1

        if lines != False:
            sheet.merge_range(j, 1, j + 1, 20, 'Mvt du Stock', merge_format)
            m = j + 2

            sheet.write(m, 1, 'Article', merge_format2)
            sheet.write(m, 2, 'Categorie', merge_format2)
            sheet.write(m, 3, 'Stock Initial', merge_format2)
            sheet.write(m, 4, 'Receptions', merge_format2)
            sheet.write(m, 5, 'Fabrications', merge_format2)
            sheet.write(m, 6, 'Inventaire (+)', merge_format2)
            sheet.write(m, 7, 'Retour (Client)', merge_format2)
            sheet.write(m, 8, 'Retour (NCF)', merge_format2)
            sheet.write(m, 9, 'Retour (Consommation)', merge_format2)
            sheet.write(m, 10, 'Retour (Perime)', merge_format2)
            sheet.write(m, 11, 'Retour (Rebut)', merge_format2)
            sheet.write(m, 12, 'Consommation', merge_format2)
            sheet.write(m, 13, 'Consommation Labo', merge_format2)
            sheet.write(m, 14, 'Inventaire (-)', merge_format2)
            sheet.write(m, 15, 'Retour (Fournisseur)', merge_format2)
            sheet.write(m, 16, 'Vente', merge_format2)
            sheet.write(m, 17, 'NFC', merge_format2)
            sheet.write(m, 18, 'Perime', merge_format2)
            sheet.write(m, 19, 'Rebut', merge_format2)
            sheet.write(m, 20, 'Stock Final', merge_format2)
            m += 1



            # sheet.write(m + 3, i, "%.2f" % line.get('fabrication'), merge_format2)

            for line in lines:
                sheet.write(m, 1, line.get('product'), merge_format2)
                sheet.write(m, 2, line.get('categ'), merge_format2)
                sheet.write(m, 3, line.get('stock_initial'), merge_format2)
                sheet.write(m, 4, line.get('reception'), merge_format2)
                sheet.write(m, 5, line.get('fabrication'), merge_format2)
                sheet.write(m, 6, line.get('inventaire_plus'), merge_format2)
                sheet.write(m, 7, line.get('retour_client'), merge_format2)
                sheet.write(m, 8, line.get('ncf_retour'), merge_format2)
                sheet.write(m, 9, line.get('consommation_retour'), merge_format2)
                sheet.write(m, 10, line.get('retour_perime'), merge_format2)
                sheet.write(m, 11, line.get('retour_rebut'), merge_format2)
                sheet.write(m, 12, line.get('consommation'), merge_format2)
                sheet.write(m, 13, line.get('consommation_labo'), merge_format2)
                sheet.write(m, 14, line.get('inventaire_moins'), merge_format2)
                sheet.write(m, 15, line.get('retour_fournisseur'), merge_format2)
                sheet.write(m, 16, line.get('vente'), merge_format2)
                sheet.write(m, 17, line.get('ncf'), merge_format2)
                sheet.write(m, 18, line.get('perime'), merge_format2)
                sheet.write(m, 19, line.get('rebut'), merge_format2)
                sheet.write(m, 20, line.get('stock_final'), merge_format2)
                m += 1
