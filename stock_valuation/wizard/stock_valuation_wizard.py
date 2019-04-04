# -*- coding: utf-8 -*-

from datetime import datetime, date

from dateutil.relativedelta import *

from odoo import models, fields, api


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
