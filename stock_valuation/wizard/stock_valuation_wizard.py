# -*- coding: utf-8 -*-

from datetime import datetime, date

import xlwt
from dateutil.relativedelta import *

from odoo import models, fields, api, _


class StockValuationAbstract(models.TransientModel):
    _name = 'stock_valuation.stock_valuation_wizard'

    company_id = fields.Many2one("res.company", "Company", default=lambda self: self.env.user.company_id)
    warehouse_ids = fields.Many2many("stock.warehouse", "wizard_warehouse_rel", string="Warehouses")
    location_ids = fields.Many2many("stock.location", string="Locations", domain=[('usage', '=', 'internal')])
    date_from = fields.Date("From Date", required=True, default=date.today().replace(day=1))
    date_to = fields.Date("To Date", required=True, default=date.today().replace(day=1) + relativedelta(day=31))
    display_only_summary = fields.Boolean("Display Only Summary?")
    dangerous_only = fields.Boolean("Display Only dangerous?")

    category_ids = fields.Many2many("product.category", string="Categories")

    def print_warehouse_names(self):
        if not self.warehouse_ids:
            return "All"
        str = ""
        for warehouse in self.warehouse_ids:
            str += warehouse.name + "\t"
        return str

    def get_all_companies(self):
        return self.env['res.company'].search([])

    def get_all_categories(self):
        return self.env['product.category'].search([]).mapped('id')

    def calculate_beginning_qty(self, product, date_from, location_ids=[]):
        year = datetime.strptime(str(self.date_to), '%Y-%m-%d').year
        if location_ids:
            stock_moves = self.env['stock.move'].search(['&', '&', '|',
                                                         ("product_id", "=", product.id),
                                                         ("date", "<", date_from),
                                                         ('location_dest_id', 'in', location_ids),
                                                         ('location_id', 'in', location_ids)])
        else:
            stock_moves = self.env['stock.move'].search([("product_id", "=", product.id),
                                                         ("date", "<", date_from)])
        beginning_qty = 0
        for stock_move in stock_moves:
            if stock_move.location_id.usage == 'inventory' and stock_move.location_dest_id.usage == 'internal':
                beginning_qty += stock_move.product_qty
            elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'inventory':
                beginning_qty -= stock_move.product_qty
            elif stock_move.location_id.usage == 'supplier' and stock_move.location_dest_id.usage == 'internal':
                beginning_qty += stock_move.product_qty
            elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'customer':
                beginning_qty -= stock_move.product_qty
        return beginning_qty

    def calculate_validation_lines(self):
        move_domain = [('date', '>=', self.date_from), ('date', '<=', self.date_to)]
        if self.company_id:
            move_domain.append(('company_id', '=', self.company_id.id))
        location_ids = self.location_ids.ids if self.location_ids else []
        if self.warehouse_ids:
            for warehouse in self.warehouse_ids:
                parent_location_id = self.env['stock.location'].search([('name', '=', warehouse.code)])
                locations = self.env['stock.location'].search([('location_id', '=', parent_location_id.id),
                                                               ('usage', '=', 'internal')])
                for location in locations:
                    location_ids.append(location.id)
        if len(location_ids) != 0:
            move_domain.append('|')
            move_domain.append(('location_id', 'in', location_ids))
            move_domain.append(('location_dest_id', 'in', location_ids))
        product_domain = [('type', '!=', 'service'),
                          ('categ_id', 'in', self.category_ids.ids)] if self.category_ids \
            else [('type', '!=', 'service')]
        if self.dangerous_only:
            product_domain.append(('is_dangerous', '=', True))
        product_ids = self.env['product.product'].with_context(dict(
            self.env.context,
            to_date=self.date_from,
            location=location_ids if location_ids else False,
            warehouse=self.warehouse_ids.ids if self.warehouse_ids else False,
        )).search(product_domain)
        lines = []
        stock_move_ids = self.env['stock.move'].search(move_domain)
        for product in product_ids:
            product_move_ids = stock_move_ids.filtered(lambda move: move.product_id == product)
            sale_qty = 0
            internal_qty = 0
            adjustment_qty = 0
            received_qty = 0
            for stock_move in product_move_ids:
                if stock_move.location_id.usage == 'inventory' and stock_move.location_dest_id.usage == 'internal':
                    adjustment_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'inventory':
                    adjustment_qty -= stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'internal':
                    internal_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'customer':
                    sale_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'supplier' and stock_move.location_dest_id.usage == 'internal':
                    received_qty += stock_move.product_qty

            # beginning_qty = self.calculate_beginning_qty(product, self.date_from, location_ids)
            beginning_qty = product.qty_available
            ending_qty = received_qty - sale_qty + beginning_qty + adjustment_qty
            cost = self.get_history_price(product.id, self.company_id.id, self.date_to)

            record = {
                'beginning_qty': beginning_qty,
                'product_id': product.id,
                'received_qty': received_qty,
                'adjustment_qty': adjustment_qty,
                'internal_qty': internal_qty,
                'sale_qty': sale_qty * -1,
                'cost': cost,
                'ending_qty': ending_qty,
                'total_value': abs(ending_qty) * cost,
                'company_id': self.company_id.id
            }

            lines.append(record)
        return lines

    @api.multi
    def get_history_price(self, product_id, company_id, date=None):
        history = self.env['product.price.history'].search([
            ('company_id', '=', company_id or self.env.user.company_id.id),
            ('product_id', '=', product_id),
            ('datetime', '<=', date or fields.Datetime.now())], order='datetime desc,id desc', limit=1)
        return history.cost or 0.0

    def get_data(self):
        data = {}
        data['lines'] = self.calculate_validation_lines()
        data['warehouses'] = self.print_warehouse_names()
        data['date_from'] = self.date_from
        data['date_to'] = self.date_to
        data['display_only_summary'] = self.display_only_summary
        data['all_categories'] = self.get_all_categories()
        data['company_ids'] = self.company_id.id if self.company_id else self.get_all_companies().mapped('id')
        return data

    @api.multi
    def generate_pdf_report(self):
        return self.env.ref('stock_valuation.stock_valuation_pdf_report').report_action([], data=self.get_data())

    @api.multi
    def generate_xls_report(self):
        workbook = self.create_workbook()
        return self.env['report.xls'].report_action(workbook, _('Stock Balance Excel'))

    def create_workbook(self):
        data = self.get_data()
        lines = data.get('lines')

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
        sheet = workbook.add_sheet(_('Stock Balance'))

        # ***************** HEADER ***************** #

        sheet.write(0, 0, _('Product'), teal)
        sheet.write(0, 1, _('Start'), teal)
        sheet.write(0, 2, _('Received'), teal)
        sheet.write(0, 3, _('Sales'), teal)
        sheet.write(0, 4, _('Internal'), teal)
        sheet.write(0, 5, _('Adjustment'), teal)
        sheet.write(0, 6, _('Final'), teal)
        sheet.write(0, 7, _('Cost'), teal)
        sheet.write(0, 8, _('Total Value'), teal)

        # ***************** Lines ***************** #
        l = 1
        for line in lines:
            sheet.write(l, 0, self.env['product.product'].browse(line.get('product_id')).display_name)
            sheet.write(l, 1, line.get('beginning_qty'))
            sheet.write(l, 2, line.get('received_qty'))
            sheet.write(l, 3, line.get('sale_qty'))
            sheet.write(l, 4, line.get('internal_qty'))
            sheet.write(l, 5, line.get('adjustment_qty'))
            sheet.write(l, 6, line.get('ending_qty'))
            sheet.write(l, 7, float('%.2f' % line.get('cost')))
            sheet.write(l, 8, float('%.2f' % line.get('total_value')))
            l += 1

        sheet.col(0).width = 256 * 72
        sheet.col(1).width = 256 * 15
        sheet.col(2).width = 256 * 15
        sheet.col(3).width = 256 * 15
        sheet.col(4).width = 256 * 15
        sheet.col(5).width = 256 * 15
        sheet.col(6).width = 256 * 15
        sheet.col(7).width = 256 * 15
        sheet.col(8).width = 256 * 15

        return workbook
