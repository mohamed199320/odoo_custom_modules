# -*- coding: utf-8 -*-
from odoo import models, fields, api
from datetime import datetime


class StockValuationAbstract(models.TransientModel):
    _name = 'stock_valuation.stock_valuation_wizard'

    company_id = fields.Many2one("res.company", "Company")
    warehouse_ids = fields.Many2many("stock.warehouse", "wizard_warehouse_rel",  string="Warehouses")
    location_id = fields.Many2one("stock.location", "Locations")
    date_from = fields.Date("From Date", required=True)
    date_to = fields.Date("To Date", required=True)
    display_only_summary = fields.Boolean("Display Only Summary?")

    category_ids = fields.Many2many("product.category", string="Categories")
    stock_valuation_lines = fields.One2many('stock_valuation.stock_valuation_line', "stock_valuation_id",
                                            'Valuation lines')
    total_beginning = fields.Float("Beginning", compute="calculate_totals")
    total_sale = fields.Float("Sale", compute="calculate_totals")
    total_internal = fields.Float("Internal", compute="calculate_totals")
    total_internal_in = fields.Float("Internal (IN)", compute="calculate_totals")
    total_internal_out = fields.Float("Internal (OUT)", compute="calculate_totals")
    total_receive = fields.Float("Receive", compute="calculate_totals")
    total_adjustment = fields.Float("Adjustment", compute="calculate_totals")
    total_ending = fields.Float("Ending", compute="calculate_totals")
    total_cost = fields.Float("Cost", compute="calculate_totals")
    total_total_value = fields.Float("Total Value", compute="calculate_totals")

    def print_warehouse_names(self):
        if not self.warehouse_ids:
            return "All"
        str = ""
        for warehouse in self.warehouse_ids:
            str += warehouse.name + "\t"
        return str


    def calculate_totals(self):
        res = {
            'total_beginning': 0,
            'total_sale': 0,
            'total_internal': 0,
            'total_receive': 0,
            'total_adjustment': 0,
            'total_ending': 0,
            'total_total_value': 0,
        }
        for line in self.stock_valuation_lines:
            res['total_beginning'] += line.beginning_qty
            res['total_sale'] += line.sale_qty
            res['total_internal'] += line.internal_qty
            res['total_internal_in'] += line.internal_qty_in
            res['total_internal_out'] += line.internal_qty_out
            res['total_receive'] += line.received_qty
            res['total_adjustment']  += line.adjustment_qty
            res['total_ending'] += line.ending_qty
            res['total_total_value'] += line.total_value
            res['total_cost'] += line.cost
        return res

    def get_all_companies(self):
        return self.env['res.company'].search([])

    def get_all_categories(self):
        return self.env['product.category'].search([]).mapped('id')

    def calculate_beginning_qty(self, product, date_from, location_ids=[]):
        year = datetime.strptime(str(self.date_to), '%Y-%m-%d').year
        first_day_in_year = datetime.strptime("{0}-01-01".format(year), '%Y-%m-%d').date()
        if location_ids:
            stock_moves = self.env['stock.move'].search(['&', '&', '&', '|',
                                                         ("product_id", "=", product.id),
                                                         ("date", "<", date_from),
                                                         # ("date", ">=", str(first_day_in_year)),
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
            elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'internal':
                beginning_qty += stock_move.product_qty
            elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'customer':
                beginning_qty -= stock_move.product_qty
        return beginning_qty

    def calculate_validation_lines(self):
        move_domain = [('date', '>=', self.date_from), ('date', '<=', self.date_to)]
        if self.company_id:
            move_domain.append(('company_id', '=', self.company_id.id))
        location_ids = [self.location_id] if self.location_id else []
        if self.warehouse_ids:
            for warehouse in self.warehouse_ids:
                parent_location_id = self.env['stock.location'].search([('name', '=', warehouse.code)])
                locations = self.env['stock.location'].search([('location_id', '=', parent_location_id.id),
                                                               ('usage', '=', 'internal')])
                for location in locations:
                    location_ids.append(location.id)
        if len(location_ids) != 0:
            move_domain.append('&')
            move_domain.append('|')
            move_domain.append(('location_id', 'in', location_ids))
            move_domain.append(('location_dest_id', 'in', location_ids))
        product_ids = self.env['product.product'] \
            .search([('categ_id', 'in', [category.id for category in self.category_ids])] if self.category_ids else [])
        lines = []
        for product in product_ids:
            if product.type == 'service':
                continue
            domain = move_domain[:]
            domain.append(('product_id', '=', product.id))
            stock_move_ids = self.env['stock.move'].search(domain)
            sale_qty = 0
            internal_qty = 0
            internal_qty_in = 0
            internal_qty_out = 0
            adjustment_qty = 0
            received_qty = 0
            OUT_DEST_LOC = ['MGPROD', 'MGEXP']
            for stock_move in stock_move_ids:
                if stock_move.location_id.usage == 'inventory' and stock_move.location_dest_id.usage == 'internal':
                    received_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'inventory':
                    adjustment_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'internal':
                    if stock_move.location_dest_id.name in OUT_DEST_LOC:
                        internal_qty_out += stock_move.product_qty
                    else:
                        internal_qty_in += stock_move.product_qty
                    internal_qty += stock_move.product_qty
                elif stock_move.location_id.usage == 'internal' and stock_move.location_dest_id.usage == 'customer':
                    sale_qty += stock_move.product_qty

            beginning_qty = self.calculate_beginning_qty(product, self.date_from, location_ids)
            ending_qty = received_qty + sale_qty + beginning_qty + adjustment_qty + internal_qty
            cost = self.get_history_price(product.id, self.company_id.id, self.date_to)

            record = {
                    'beginning_qty': beginning_qty,
                    'product_id': product.id,
                    'received_qty': received_qty,
                    'internal_qty_out': internal_qty_out,
                    'internal_qty_in': internal_qty_in,
                    'adjustment_qty': adjustment_qty * -1,
                    'internal_qty': internal_qty,
                    'sale_qty': sale_qty * -1,
                    'cost': cost,
                    'ending_qty': ending_qty,
                    'total_value': ending_qty * cost,
                    'company_id': self.company_id.id

                }

            lines.append(record)
        return lines

    def get_data(self):
        data = {}
        data['lines'] = self.calculate_validation_lines()
        data['totals'] = self.calculate_totals()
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
    def get_history_price(self, product_id, company_id, date=None):
        history = self.env['product.price.history'].search([
            ('company_id', '=', company_id),
            ('product_id', '=', product_id),
            ('datetime', '<=', date or fields.Datetime.now())], order='datetime desc,id desc', limit=1)
        return history.cost or 0.0

    @api.multi
    def generate_xls_report(self):
        import pdb
        pdb.set_trace()
        return self.env.ref('stock_valuation.report_stock_valuation_xlsx').report_action([], data=self.get_data())
