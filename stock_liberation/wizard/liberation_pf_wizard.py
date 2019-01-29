# -*- coding:utf-8 -*-

from datetime import datetime
import calendar
from dateutil import relativedelta
import xlwt
from odoo import models, fields, api, _
from odoo.exceptions import UserError


class LiberationPfWizard(models.TransientModel):
    _name = 'liberation.pf.wizard'

    date_from = fields.Date(string='From', required=True, default=fields.Date.today().replace(month=1, day=1))
    date_to = fields.Date(string='To', required=True, default=fields.Date.today().replace(month=12, day=31))

    product_template_ids = fields.Many2many('product.template',
                                            string="Products list",
                                            default=lambda self: self.env['product.template'].
                                            search([('categ_id.type_id', '=',
                                                     self.env.ref('product_pharm.product_category_type_pf').id)]))

    @api.multi
    def print_report_xls(self):
        workbook = self.create_workbook()
        return self.env['report.xls'].report_action(workbook, _('Liberation PF Excel'))

    def get_product_qty_by_month(self, product_id, date_from, date_to, move_ids):
        quantity = sum(move_ids.filtered(
            lambda move: date_from <= datetime.strptime(move.picking_id.scheduled_date.strftime(
                '%d-%m-%Y'), '%d-%m-%Y') <= date_to and move.product_id in product_id.mapped('product_variant_ids')
        ).mapped('quantity_done'))
        return quantity

    def get_report_data(self):
        data = {}
        product_pf_ids = self.product_template_ids
        picking_ids = self.env['stock.picking'].search([('state', '=', 'done'),
                                                        ('picking_type_id', '=',
                                                         self.env.ref('stock_liberation.liberation_pf').id)])
        move_ids = picking_ids.mapped('move_ids_without_package').filtered(
            lambda move: move.product_id in product_pf_ids.mapped('product_variant_ids')
        )

        date_from = self.date_from
        date_to = self.date_to
        years = relativedelta.relativedelta(date_to, date_from).years
        year_to = date_from.year + years

        for product in product_pf_ids:
            line = {}
            year = date_from.year

            while year <= year_to:
                max_month = date_to.month if year == year_to else 12
                for i in range(1, max_month + 1):
                    date_month_from = datetime.strptime("1-%s-%s" % (i, year), "%d-%m-%Y")
                    date_month_to = datetime.strptime(
                        "%s-%s-%s" % (calendar.monthrange(year, i)[1] if i != max_month else date_to.day, i, year),
                        "%d-%m-%Y")
                    quantity = self.get_product_qty_by_month(product, date_month_from, date_month_to, move_ids)
                    line['%s_%s' % (year, i)] = quantity

                year += 1
            data[str(product.id)] = line

        return product_pf_ids, data

    def create_workbook(self):
        product_pf_ids, data = self.get_report_data()
        months = [
            _('JANUARY'),
            _('FEBRUARY'),
            _('MARCH'),
            _('APRIL'),
            _('MAY'),
            _('JUNE'),
            _('JULY'),
            _('AUGUST'),
            _('SEPTEMBER'),
            _('OCTOBER'),
            _('NOVEMBER'),
            _('DECEMBER'),
        ]
        date_from = self.date_from
        date_to = self.date_to
        years = relativedelta.relativedelta(date_to, date_from).years
        workbook = xlwt.Workbook()
        xlwt.add_palette_colour("teal", 0x21)
        workbook.set_colour_RGB(0x21, 0, 128, 128)
        xlwt.add_palette_colour("magenta", 0x22)
        workbook.set_colour_RGB(0x22, 224, 17, 95)
        xlwt.add_palette_colour("light_grey", 0x23)
        workbook.set_colour_RGB(0x23, 222, 222, 222)
        style_center = xlwt.easyxf(
            'font:height 220;align: horiz center, vert center;border: left thin,right thin,top thin,bottom thin')
        colorized = xlwt.easyxf(
            'font:height 220,bold True;pattern: pattern solid, fore_colour light_grey;align: horiz center, vert center; '
            'border: left thin,right thin,top thin,bottom thin')
        dark_colorized = xlwt.easyxf(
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
        sheet = workbook.add_sheet(_('Liberation PF'))

        year = date_from.year
        year_to = date_from.year + years

        col_month = 2
        while year <= year_to:
            max_month = date_to.month if year == year_to else 12
            sheet.write_merge(0, 0, col_month, col_month + max_month, year, magenta)
            for i in range(0, max_month):
                sheet.write(1, col_month, months[i], teal)
                if i == max_month - 1:
                    sheet.write(1, col_month + 1, _('TOTAL/PRODUCT'), magenta)

                line = 2
                total_month = 0
                total_global = 0
                for product in product_pf_ids:
                    quantity = data[str(product.id)]['%s_%s' % (year, i + 1)]
                    sheet.write(line, col_month, '%.2f' % quantity, style_center)
                    total_month += quantity

                    if i == max_month - 1:
                        total_year = 0
                        for j in range(0, max_month):
                            total_year += data[str(product.id)]['%s_%s' % (year, j + 1)]
                        sheet.write(line, col_month + 1, '%.2f' % total_year, colorized)
                        total_global += total_year
                    line += 1
                sheet.write(line, col_month, '%.2f' % total_month, colorized)
                if i == max_month - 1:
                    col_month += 1
                    sheet.write(line, col_month, '%.2f' % total_global, dark_colorized)

                col_month += 1

            year += 1
        sheet.write(1, 0, _('N°'), magenta)
        sheet.write(1, 1, _('PRODUCT'), magenta)
        line = 2
        for product in product_pf_ids:
            sheet.write(line, 0, line - 1, colorized)
            sheet.write(line, 1, product.name, colorized)
            line += 1
        sheet.write_merge(line, line, 0, 1, _('TOTAL/MONTH'), magenta)
        sheet.col(1).width = 256 * 30
        for i in range(2, (years + 1) * 13 + 5):
            sheet.col(i).width = 256 * 22

        return workbook
