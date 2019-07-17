# -*- coding:utf-8 -*-
from odoo import models, api, _
import xlwt


class SalePrevisionWizard(models.TransientModel):
    _inherit = "sale.prevision.wizard"

    @api.multi
    def compute_prevision_lines(self):
        data = super(SalePrevisionWizard, self).compute_prevision_lines()
        lines = data.get('lines')
        updated_lines = []
        for line in lines:
            prevision_line_id = self.env['sale.prevision'].search([
                ('fiscal_year_id', '=', self.fiscal_year_id.id)
            ], limit=1).mapped('prevision_line_ids').filtered(
                lambda pl: pl.product_template_id.id == line.get('product_id')
            )
            if len(prevision_line_id) > 0:
                prevision_line_id = prevision_line_id[0]
            initial_qty = prevision_line_id.initial_qty
            new_qty = line['must_be_produced'] - initial_qty
            line['must_be_produced'] = new_qty if new_qty >= 0 else 0
            updated_lines.append(dict(line, initial_qty=initial_qty))
        data['lines'] = updated_lines
        return data


    def create_workbook(self):
        data = self.get_report_data()
        warehouse_ids = self.env['stock.warehouse'].search([('id', 'in', data['warehouse_ids'])])
        location_ids = self.env['stock.location'].search([('id', 'in', data['location_ids'])])
        workbook = xlwt.Workbook()
        xlwt.add_palette_colour("teal", 0x21)
        workbook.set_colour_RGB(0x21, 0, 128, 128)
        xlwt.add_palette_colour("magenta", 0x22)
        workbook.set_colour_RGB(0x22, 224, 17, 95)
        style_center = xlwt.easyxf(
            'font:height 220;align: horiz center, vert center;border: left thin,right thin,top thin,bottom thin')
        style_number = xlwt.easyxf(
            'font:height 220;align: horiz center, vert center;border: left thin,right thin,top thin,bottom thin')
        style_number.num_format_str = '# ##0,00'
        colorized = xlwt.easyxf(
            'font:height 220,bold True;pattern: pattern solid, fore_colour gray25;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        teal = xlwt.easyxf(
            'font:height 220,colour white,bold True;pattern: pattern solid, '
            'fore_colour teal;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        magenta = xlwt.easyxf(
            'font:height 220,colour white,bold True;pattern: pattern solid, '
            'fore_colour magenta;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        sheet = workbook.add_sheet(_('Sales previsions'))
        sheet.write(0, 0, _('PRODUCT'), magenta)
        sheet.write(0, 1, _('FORM'), magenta)
        sheet.write(0, 2, _('INVENTORY'), teal)
        sheet.write(0, 3, _('PREVISION'), teal)
        sheet.write(0, 4, _('PRODUCTION'), teal)
        sheet.write(0, 5, _('P1'), teal)
        sheet.write(0, 6, _('P2'), teal)
        sheet.write(0, 7, _('P3'), teal)
        sheet.write(0, 8, _('P4'), teal)
        col = 9
        for warehouse in warehouse_ids:
            sheet.write(0, col, '%s \n (%s)' % (warehouse.name, _('MONTH SALES')), teal)
            col += 1
        sheet.write(0, col, '%s \n (%s)' % ('Total', _('MONTH SALES')), magenta)
        col += 1
        for warehouse in warehouse_ids:
            sheet.write(0, col, '%s \n (%s)' % (warehouse.name, _('YEAR SALES')), teal)
            col += 1
        sheet.write(0, col, _('Total Sales'), magenta)
        col += 1
        sheet.write(0, col, _('Actual Stock'), teal)
        col += 1
        for location in location_ids:
            sheet.write(0, col, location.display_name, teal)
            col += 1
        sheet.write(0, col, _('Security'), teal)
        col += 1
        sheet.write(0, col, _('Initial Quantity'), teal)
        col += 1
        sheet.write(0, col, _('Remains to be manufactured'), teal)
        row = 1
        for line in data['lines']:
            style = colorized if line['security'] > line['total_qty'] else style_center
            sheet.write(row, 0, line['product'], style)
            sheet.write(row, 1, line['form'], style)
            sheet.write(row, 2, line['inventory'], style_number)
            sheet.write(row, 3, line['prevision_qty'], style_number)
            sheet.write(row, 4, line['productions'], style_number)
            sheet.write(row, 5, line['p1'], style_number)
            sheet.write(row, 6, line['p2'], style_number)
            sheet.write(row, 7, line['p3'], style_number)
            sheet.write(row, 8, line['p4'], style_number)

            col = 9
            for warehouse in warehouse_ids:
                sheet.write(row, col, line['%s_month' % warehouse.code], style_number)
                col += 1
            sheet.write(row, col, line['sales_total_month'], style_number)
            col += 1
            for warehouse in warehouse_ids:
                sheet.write(row, col, line['%s_year' % warehouse.code], style_number)
                col += 1
            sheet.write(row, col, line['sales_total_year'], style_number)
            col += 1
            sheet.write(row, col, line['total_qty'], style_number)
            col += 1
            for location in location_ids:
                sheet.write(row, col, line['stock_location_%s' % location.id], style_number)
                col += 1
            sheet.write(row, col, line['security'], style_number)
            col += 1
            sheet.write(row, col, line['initial_qty'], style_number)
            col += 1
            sheet.write(row, col, line['must_be_produced'], style_number)
            row += 1
        for i in range(0, len(warehouse_ids) * 2 + len(location_ids) + 14):
            sheet.col(i).width = 256 * 15
        return workbook
