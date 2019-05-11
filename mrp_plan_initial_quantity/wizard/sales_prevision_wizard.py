# -*- coding:utf-8 -*-

from datetime import datetime

import xlwt

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SalesPrevisionLineWizard(models.TransientModel):
    _inherit = "sale.prevision.line.wizard"

    initial_qty = fields.Integer(
        'Initial quantity',
    )


class SalePrevisionWizard(models.TransientModel):
    _inherit = "sale.prevision.wizard"

    @api.onchange('fiscal_year_id')
    def on_fiscal_year_change(self):
        lines = []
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
                    'initial_qty': line.initial_qty,
                })
                lines.append((0, 0, {
                    'product_template_id': line.product_template_id.id,
                    'prevision_qty': line.prevision_qty,
                    'initial_qty': line.initial_qty,
                }))
            if wizard_lines:
                records = self.env['sale.prevision.line.wizard'].create(wizard_lines)
            self.date_from = self.fiscal_year_id.date_from.replace(day=1, month=1)
            self.date_to = self.fiscal_year_id.date_to.replace(day=31, month=12)
        self.prevision_line_ids = records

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
                'product_id': line.product_template_id.id,
                'product': line.product_template_id.name,
                'form': line.pharmaceutical_form.name,
                'inventory': line.compute_inventory(date_from, date_to, location_ids),
                'prevision_qty': line.prevision_qty,
                'initial_qty': line.initial_qty,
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
        data = self.get_report_data()

        return self.with_context({
            'lines': [{
                'product_id': line.get('product_id'),
                'product_qty': line.get('must_be_produced'),
                'initial_qty': line.get('initial_qty'),
            } for line in data.get('lines')]

        }).env.ref('sales_prevision.sales_prevision_report_html').report_action([], data=data)
