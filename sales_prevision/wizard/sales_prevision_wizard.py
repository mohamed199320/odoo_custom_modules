# -*- coding:utf-8 -*-

from datetime import datetime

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
        default=lambda self: self.env['stock.location'].search([('is_sale_location', '=', True)])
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
            import pdb
            pdb.set_trace()
            self.location_ids = locations
            domain.append(('id', 'in', locations.ids))
        return {
            'domain': {
                'locations_ids': domain
            }
        }

    @api.onchange('fiscal_year_id')
    def on_fiscal_year_change(self):
        lines = []
        if self.fiscal_year_id:
            sale_prevision_id = self.env['sale.prevision'].search([
                ('fiscal_year_id', '=', self.fiscal_year_id.id)
            ], limit=1)
            for line in sale_prevision_id.prevision_line_ids:
                lines.append((0, 0, {
                    'product_template_id': line.product_template_id.id,
                    'prevision_qty': line.prevision_qty,
                }))
            self.date_from = self.fiscal_year_id.date_from.replace(day=1, month=1)
            self.date_to = self.fiscal_year_id.date_to.replace(day=31, month=12)
        self.prevision_line_ids = lines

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

        date_from = self.date_from
        date_to = self.date_to
        month = datetime.strptime(str(self.date), '%Y-%m-%d').month
        lines = []
        for line in self.prevision_line_ids:
            production, p1, p2, p3, p4 = line.compute_production(date_from, date_to, location_ids)
            data = {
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
    def print_report(self):
        sale_prevision_id = self.env['sale.prevision'].search([
            ('fiscal_year_id', '=', self.fiscal_year_id.id)
        ], limit=1)
        if not sale_prevision_id:
            raise UserError(
                _('There is no prevision data for this fiscal year !')
            )
        data = self.compute_prevision_lines()
        return self.env.ref('sales_prevision.sales_prevision_report_html').report_action([], data=data)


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
            ('product_tmpl_id', '<=', self.product_template_id.id),
        ]
        if location_ids:
            domain.append(('location_dest_id', 'in', location_ids.ids))
        production_ids = self.env['mrp.production'].search(domain)
        production = p1 = p2 = p3 = p4 = 0
        year = datetime.strptime(str(date_from), '%Y-%m-%d').year
        for production_id in production_ids:
            production += production_id.qty_produced
            if year + '-03' + '-31' >= production.date_finished >= year + '-01' + '-01':
                p1 += production_id.qty_produced
            elif year + '-06' + '-30' >= production.date_finished >= year + '-04' + '-01':
                p2 += production_id.qty_produced
            elif year + '-09' + '-30' >= production.date_finished >= year + '-07' + '-01':
                p3 += production_id.qty_produced
            elif year + '-12' + '-31' >= production.date_finished >= year + '-10' + '-01':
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
        return sum(self.env['stock.quant'].search([
            ('product_id', 'in', self.product_template_id.product_variant_ids.ids),
            ('location_id', '=', location_id.id),
        ]).mapped('quantity'))
