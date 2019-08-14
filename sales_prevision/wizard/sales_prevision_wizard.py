# -*- coding:utf-8 -*-

from datetime import datetime

import xlwt

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SalePrevisionWizard(models.TransientModel):
    _name = "sale.prevision.wizard"

    date = fields.Date(
        'Date',
        default=fields.date.today(),
        readonly=True
    )
    date_from = fields.Date(
        'From Date',
        default=fields.date.today().replace(month=1, day=1),
        required=True
    )
    date_to = fields.Date(
        'To Date',
        default=fields.date.today().replace(month=12, day=31),
        required=True
    )
    fiscal_year_id = fields.Many2one(
        'account.fiscal.year',
        'Fiscal Year',
        required=True
    )
    prevision_line_ids = fields.Many2many(
        'sale.prevision.line.wizard',
        string='Lines',
    )
    location_ids = fields.Many2many(
        'stock.location',
        string='Locations',
        # default=lambda self: self.env['stock.location'].search([('is_sale_location', '=', True)])
    )
    warehouse_ids = fields.Many2many(
        'stock.warehouse',
        string='Warehouses'
    )

    @api.onchange('warehouse_ids')
    def on_warehouses_change(self):
        domain = [('is_sale_location', '=', True)]
        if self.warehouse_ids:
            locations = self.location_ids = self.env['stock.location'].search(domain).filtered(
                lambda location: any(
                    str(location.display_name).startswith(warehouse.code) for warehouse in self.warehouse_ids
                )
            )
            self.location_ids = locations
            domain.append(('id', 'in', locations.ids))
        return {
            'domain': {
                'locations_ids': domain
            }
        }

    @api.onchange('fiscal_year_id')
    def on_fiscal_year_change(self):
        if self.fiscal_year_id:
            self.date_from = self.fiscal_year_id.date_from.replace(day=1, month=1)
            self.date_to = self.fiscal_year_id.date_to.replace(day=31, month=12)

    @api.model
    def compute_quantity(self, product_template_id, location_id):
        quantities = []
        for product in product_template_id.product_variant_ids:
            quantities.append(
                self.env['stock.quant']._get_available_quantity(
                    product_id=product,
                    location_id=location_id,
                    strict=False
                )
            )
        return sum(quantities)

    @api.multi
    def compute_prevision_lines(self):
        warehouse_ids = self.warehouse_ids
        if not warehouse_ids:
            warehouse_ids = self.env['stock.warehouse'].search([])

        location_ids = self.location_ids
        if not location_ids:
            if self.warehouse_ids:
                location_ids = self.env['stock.location'].filtered(
                    lambda location: any(
                        str(location.display_name).startswith(code) for code in
                        self.warehouse_ids.mapped('code')) and location.usage == 'internal'
                )
            else:
                location_ids = self.env['stock.location'].search([('usage', '=', 'internal')])

        wizard_lines = []
        records = False
        if self.fiscal_year_id:
            sale_prevision_id = self.env['sale.prevision'].search([
                ('fiscal_year_id', '=', self.fiscal_year_id.id)
            ], limit=1)
            for line in sale_prevision_id.prevision_line_ids:
                wizard_lines.append({
                    'product_template_id': line.product_template_id.id,
                    'prevision_qty': line.prevision_qty,
                })
            if wizard_lines:
                records = self.env['sale.prevision.line.wizard'].create(wizard_lines)

        date_from = self.date_from
        date_to = self.date_to
        month = datetime.strptime(str(self.date), '%Y-%m-%d').month
        lines = []
        for line in records:
            production, p1, p2, p3, p4 = line.compute_production(date_from, date_to, location_ids)
            data = {
                'product_id': line.product_template_id.id,
                'product': line.product_template_id.name,
                'form': line.pharmaceutical_form.name,
                'inventory': line.compute_inventory(date_from, date_to, location_ids),
                'prevision_qty': line.prevision_qty,
                'productions': production,
                'p1': p1,
                'p2': p2,
                'p3': p3,
                'p4': p4,
            }

            total_month = total_year = 0
            for warehouse_id in warehouse_ids:
                data['stock_%s' % warehouse_id.code] = self.compute_quantity(
                    line.product_template_id,
                    warehouse_id.view_location_id
                )
                month_sales, year_sales = line.compute_sale(date_from, date_to, month, warehouse_id)
                data['%s_month' % warehouse_id.code] = month_sales
                data['%s_year' % warehouse_id.code] = year_sales
                total_month += month_sales
                total_year += year_sales
            data['sales_total_month'] = total_month
            data['sales_total_year'] = total_year

            total_qty = 0
            for location_id in location_ids:
                quantity = line.compute_quantity(location_id)
                total_qty += quantity
                data['stock_location_%s' % location_id.id] = quantity
            data['total_qty'] = total_qty

            data['security'] = int(line.prevision_qty / 6)
            data['must_be_produced'] = line.prevision_qty - data['productions']

            lines.append(data)
        return {
            'lines': lines,
            'warehouse_ids': warehouse_ids.ids,
            'location_ids': location_ids.ids,
        }

    @api.multi
    def get_report_data(self):
        this = self.sudo()
        sale_prevision_id = this.env['sale.prevision'].search([
            ('fiscal_year_id', '=', this.fiscal_year_id.id)
        ], limit=1)
        if not sale_prevision_id:
            raise UserError(
                _('There is no prevision data for this fiscal year !')
            )
        data = this.compute_prevision_lines()
        return data

    @api.multi
    def print_report(self):
        data = self.get_report_data()
        return self.with_context({
            'lines': [{
              'product_id': line.get('product_id'),
              'product_qty': line.get('must_be_produced'),
            } for line in data.get('lines')]
        }).env.ref('sales_prevision.sales_prevision_report_html').report_action([], data=data)

    @api.multi
    def print_report_xls(self):
        workbook = self.create_workbook()
        return self.env['report.xls'].report_action(workbook, _('Sales previsions Excel'))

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
            sheet.write(row, col, line['must_be_produced'], style_number)
            row += 1
        for i in range(0, len(warehouse_ids) * 2 + len(location_ids) + 14):
            sheet.col(i).width = 256 * 15
        return workbook


class SalesPrevisionLineWizard(models.TransientModel):
    _name = "sale.prevision.line.wizard"

    product_template_id = fields.Many2one(
        'product.template',
        'Product',
        required=True
    )
    pharmaceutical_form = fields.Many2one(
        'pharmaceutical.form',
        string='Pharmaceutical form',
        related='product_template_id.pharmaceutical_form',
        readonly=True
    )
    prevision_qty = fields.Integer(
        'Prevision',
        required=True
    )

    @api.multi
    def compute_inventory(self, date_from, date_to, location_ids):
        domain = [
            ('date', '>=', date_from),
            ('date', '<=', date_to),
        ]
        if location_ids:
            domain.append(('location_id', 'in', location_ids.ids))
        inventory_ids = self.env['stock.inventory'].search(domain)
        return sum(
            inventory_ids.mapped('line_ids').filtered(
                lambda line: line.product_id.product_tmpl_id == self.product_template_id
            ).mapped('product_qty')
        )

    @api.multi
    def compute_production(self, date_from, date_to, location_ids):
        domain = [
            ('date_finished', '>=', date_from),
            ('date_finished', '<=', date_to),
            ('product_tmpl_id', '=', self.product_template_id.id),
        ]
        if location_ids:
            domain.append(('location_dest_id', 'in', location_ids.ids))
        production_ids = self.env['mrp.production'].search(domain)
        production = p1 = p2 = p3 = p4 = 0
        year = datetime.strptime(str(date_from), '%Y-%m-%d').year
        for production_id in production_ids:
            production += production_id.qty_produced
            date = production_id.lot_production_date.strftime('%Y-%m-%d')
            if '%s-03-31' % year >= date >= '%s-01-01' % year:
                p1 += production_id.qty_produced
            elif '%s-06-30' % year >= date >= '%s-04-01' % year:
                p2 += production_id.qty_produced
            elif '%s-09-30' % year >= date >= '%s-07-01' % year:
                p3 += production_id.qty_produced
            elif '%s-12-31' % year >= date >= '%s-10-01' % year:
                p4 += production_id.qty_produced
        return production, p1, p2, p3, p4

    @api.multi
    def compute_sale(self, date_from, date_to, month, warehouse_id):
        invoice_ids = self.env['account.invoice'].search([
            ('date_invoice', '>=', date_from),
            ('date_invoice', '<=', date_to),
            ('type', '=', 'out_invoice'),
            ('state', 'not in', ['draft', 'cancel']),
        ]).filtered(
            lambda invoice: invoice.partner_id.warehouse_id == warehouse_id
        )

        month_invoice_ids = invoice_ids.filtered(
            lambda invoice: datetime.strptime(str(invoice.date_invoice), '%Y-%m-%d').month == month
        )

        month_sales = sum(month_invoice_ids.mapped('invoice_line_ids').filtered(
            lambda line: line.product_id.product_tmpl_id == self.product_template_id
        ).mapped('quantity'))

        year_sales = sum(invoice_ids.mapped('invoice_line_ids').filtered(
            lambda line: line.product_id.product_tmpl_id == self.product_template_id
        ).mapped('quantity'))

        return month_sales, year_sales

    @api.multi
    def compute_quantity(self, location_id):
        quantities = []
        for product in self.product_template_id.product_variant_ids:
            quantities.append(
                self.env['stock.quant']._get_available_quantity(
                    product_id=product,
                    location_id=location_id,
                    strict=True
                )
            )
        return sum(quantities)
        # return sum(self.env['stock.quant'].search([
        #     ('product_id', 'in', self.product_template_id.product_variant_ids.ids),
        #     ('location_id', '=', location_id.id),
        # ]).mapped('quantity'))
