# -*- coding:utf-8 -*-

from datetime import timedelta
import xlwt
from odoo import models, fields, api, _


class LiberationPfWizard(models.TransientModel):
    _name = 'dangerous.product.wizard'

    date_from = fields.Date(string='From', required=True, default=fields.Date.today().replace(month=1, day=1))
    date_to = fields.Date(string='To', required=True, default=fields.Date.today().replace(month=12, day=31))
    product_ids = fields.Many2many('product.product',
                                   string="Products list",
                                   default=lambda self: self.env['product.product'].search([('is_dangerous', '=', True)]))

    @api.multi
    def print_report_xls(self):
        workbook = self.create_workbook()
        return self.env['report.xls'].report_action(workbook, _('Dangerous product Excel'))

    def get_report_lines(self):
        lines = []
        for product_id in self.product_ids:
            data = {
                'product_name': product_id.name,
                'product_technical_description': product_id.technical_description,
                'onu_number': product_id.onu_number,
            }
            moves = self.env['stock.move'].search([
                ('state', '=', 'done'),
                ('product_id', '=', product_id.id),
                ('picking_id.scheduled_date', '>=', self.date_from),
            ])
            in_qty = sum(moves.filtered(
                lambda move: move.location_id.usage == 'view' and move.location_dest_id.usage == 'internal'
            ).mapped('quantity_done'))
            out_qty = sum(moves.filtered(
                lambda move: move.location_id.usage == 'internal' and move.location_dest_id.usage == 'view'
            ).mapped('quantity_done'))
            in_qty_to_selected_date = sum(moves.filtered(
                lambda move: move.picking_id.scheduled_date.date() <= self.date_to
                             and move.location_id.usage == 'view'
                             and move.location_dest_id.usage == 'internal'
            ).mapped('quantity_done'))
            out_qty_to_selected_date = sum(moves.filtered(
                lambda move: move.picking_id.scheduled_date.date() <= self.date_to
                             and move.location_id.usage == 'internal'
                             and move.location_dest_id.usage == 'view'
            ).mapped('quantity_done'))
            data['initial_stock'] = product_id.qty_available - in_qty + out_qty
            data['in_qty'] = in_qty_to_selected_date
            data['out_qty'] = out_qty_to_selected_date
            lines.append(data)
        return lines

    def create_workbook(self):
        lines = self.get_report_lines()

        date_from = self.date_from
        date_to = self.date_to
        workbook = xlwt.Workbook()
        xlwt.add_palette_colour("teal", 0x21)
        workbook.set_colour_RGB(0x21, 0, 128, 128)
        xlwt.add_palette_colour("magenta", 0x22)
        workbook.set_colour_RGB(0x22, 224, 17, 95)
        xlwt.add_palette_colour("light_grey", 0x23)
        workbook.set_colour_RGB(0x23, 222, 222, 222)

        colorized = xlwt.easyxf(
            'font:height 220,bold True;pattern: pattern solid, fore_colour light_grey;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        value = xlwt.easyxf(
            'font:height 220;align: horiz center, vert center;border: left thin,right thin,top thin,bottom thin')
        teal = xlwt.easyxf(
            'font:height 220,colour white,bold True;pattern: pattern solid, '
            'fore_colour teal;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        magenta = xlwt.easyxf(
            'font:height 220,colour white,bold True;pattern: pattern solid, '
            'fore_colour magenta;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        sheet = workbook.add_sheet(_('Liberation PF'))

        sheet.write_merge(1, 1, 0, 6, _('Monthly Declaration of Dangerous Raw Materials'), magenta)
        sheet.write_merge(2, 2, 0, 6, _('FROM %s TO %s') % (str(date_from), str(date_to)), teal)
        sheet.write(3, 0, _('NAME'), colorized)
        sheet.write(3, 1, _('DÉSIGNATION TECHNIQUE'), colorized)
        sheet.write(3, 2, _('N° ONU-CAS-CEE-EINCS'), colorized)
        sheet.write(3, 3, _('STOCK AT %s') % str(self.date_from - timedelta(days=1)), colorized)
        sheet.write(3, 4, _('ENTERED'), colorized)
        sheet.write(3, 5, _('QUANTITY USED'), colorized)
        sheet.write(3, 6, _('BALANCE AT %s') % str(self.date_to), colorized)
        l = 4
        for line in lines:
            sheet.write(l, 0, line.get('product_name'), value)
            sheet.write(l, 1, line.get('product_technical_description') or '/', value)
            sheet.write(l, 2, line.get('onu_number') or '/', value)
            sheet.write(l, 3, line.get('initial_stock'), value)
            sheet.write(l, 4, line.get('in_qty'), value)
            sheet.write(l, 5, line.get('out_qty'), value)
            sheet.write(l, 6, abs(line.get('initial_stock') + line.get('in_qty') - line.get('out_qty')), value)
            l += 1

        sheet.col(0).width = 256 * 48
        sheet.col(1).width = 256 * 72
        sheet.col(2).width = 256 * 48
        for i in range(3, 7):
            sheet.col(i).width = 256 * 28
        return workbook
