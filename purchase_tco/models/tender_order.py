# -*- coding:utf-8 -*-

# -*- coding:utf-8 -*-

import xlwt

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class TenderOrder(models.Model):
    _name = "tender.order"
    _rec_name = 'name'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char("Reference", size=64, required=True, readonly=True,
                       default=lambda self: self.env['ir.sequence'].next_by_code('tender.order'))
    state = fields.Selection([
        ('opened', 'Opened'),
        ('closed', 'Closed')
    ],
        string="Status",
        default='opened',
        copy=False,
        store=True,
        readonly=True,
        track_visibility='onchange'
    )
    date = fields.Date(
        "Date",
        required=True,
        # states={'closed': [('readonly', True)]}
    )
    procurement_ids = fields.Many2many(
        "internal.procurement.order",
        "tender_procurement_rel",
        domain=[('state', 'in', ['all_done'])],
        # states={'closed': [('readonly', True)]},
        string="Procurements")
    purchase_order_ids = fields.Many2many(
        "purchase.order",
        "tender_purchase_order_rel",
        # states={'closed': [('readonly', True)]},
        string="Purchase Orders")

    valuation_coefficient_ids = fields.One2many(
        'valuation.coefficient',
        'tender_order_id',
        # states={'closed': [('readonly', True)]},
        string='Valuations')

    @api.onchange('procurement_ids')
    def on_procurement_ids_change(self):
        res = {
            'domain': {
                'purchase_order_ids': []
            }
        }
        if self.procurement_ids:
            res['domain']['purchase_order_ids'] = [('proc_order_id', 'in', self.procurement_ids.ids)]
        return res

    @api.multi
    def calculate_best_offer(self):
        data = {
            'purchase_order_ids': [order.id for order in self.purchase_order_ids]
        }
        return self.env.ref('purchase_tco.purchase_tco_pdf').report_action([], data=data)

    @api.multi
    def print_orders(self):
        if not self.purchase_order_ids:
            raise UserError(_("No price request is selected !"))
        return self.env.ref('purchase.report_purchase_quotation').report_action(
            docids=[order.id for order in self.purchase_order_ids])

    @api.multi
    def print_tco_xls(self):
        workbook = self.create_workbook()
        return self.env['report.xls'].report_action(workbook, 'TCO Excel')

    @api.multi
    def close_tender_order(self):
        self.state = 'closed'

    def get_tco_values(self):
        purchase_orders = self.purchase_order_ids
        suppliers = purchase_orders.mapped('partner_id')
        products = self.env['product.product'].search(
            [('id', 'in', purchase_orders.mapped('order_line.product_id.id'))])
        values = []
        for product in products:
            val = {'product': product, 'suppliers': []}
            for supplier in suppliers:
                sub_val = {
                    'supplier': supplier,
                    'prices': []
                }
                for order in purchase_orders:
                    if order.partner_id != supplier:
                        continue
                    for order_line in order.order_line:
                        if order_line.product_id != product:
                            continue
                        sub_val['prices'].append({
                            'product_qty': order_line.product_qty,
                            'price_unit': order_line.price_unit,
                        })
                val['suppliers'].append(sub_val)
            values.append(val)
        template_values = []
        done = []
        for val in values:
            for supplier in val.get('suppliers'):
                for price in supplier.get('prices'):
                    to_be_done = (val.get('product'), price.get('product_qty'))
                    if to_be_done in done:
                        continue
                    done.append(to_be_done)
                    template_val = {'label': val.get('product'), 'qty': price.get('product_qty')}
                    supplier_prices = []
                    for sup in suppliers:
                        supplier_price = self.get_supplier_price_by_qty(sup, val.get('product'),
                                                                        price.get('product_qty'), values)
                        if supplier_price >= 0:
                            supplier_prices.append(supplier_price)
                        template_val[str(sup.id)] = supplier_price
                    template_val['best'] = min(supplier_prices)
                    template_values.append(template_val)
        return products, suppliers, template_values

    def get_supplier_price_by_qty(self, supplier, product, qty, values):
        for val in values:
            if val['product'] != product:
                continue
            for s in val['suppliers']:
                if s['supplier'] != supplier:
                    continue
                max_q = 0
                max_p = 0
                for q in s['prices']:
                    if q['product_qty'] > max_q:
                        max_q = q['product_qty']
                        max_p = q['price_unit']
                    if q['product_qty'] != qty:
                        continue
                    return q['price_unit']
                return max_p or -1
            break
        return -1

    @api.model
    def calculate_totals(self, values):
        total_ht = 0
        for val in values:
            total_ht += val['best']
        return {
            'ht': total_ht,
            'tva': total_ht * 19 / 100,
            'ttc': total_ht * (1 + 19 / 100)
        }

    def calculate_valuations(self):
        purchase_orders = self.purchase_order_ids
        coefficients = self.valuation_coefficient_ids
        valuations = {}
        best_mark = -1
        for order in purchase_orders:
            valuation_values = order.mapped('valuation_value_ids')
            coef_sum = 0
            value_sum = 0
            for coefficient in coefficients:
                factor = coefficient.valuation_factor_id.id
                coef = coefficient.coefficient
                valuation_value = valuation_values.filtered(lambda v: v.valuation_factor_id.id == factor)
                value = valuation_value[0].value * coef if valuation_value else 0
                coef_sum += coef
                value_sum += value
                if not valuations.get(order.partner_id.id):
                    valuations[order.partner_id.id] = {}
                valuations[order.partner_id.id][factor] = value
            global_mark = value_sum / coef_sum if coef_sum > 0 else 0
            if best_mark == -1:
                best_mark = global_mark
            elif best_mark < global_mark:
                best_mark = global_mark
            if valuations.get(order.partner_id.id):
                valuations[order.partner_id.id]['global_mark'] = global_mark
        for partner_id in purchase_orders.mapped('partner_id.id'):
            if valuations.get(partner_id):
                valuations[partner_id]['is_best'] = valuations[partner_id]['global_mark'] == best_mark
        return coefficients, valuations

    def create_workbook(self):
        products, suppliers, values = self.get_tco_values()
        factors, valuations = self.calculate_valuations()
        totals = self.calculate_totals(values),

        workbook = xlwt.Workbook()
        xlwt.add_palette_colour("teal", 0x21)
        workbook.set_colour_RGB(0x21, 0, 128, 128)
        xlwt.add_palette_colour("magenta", 0x22)
        workbook.set_colour_RGB(0x22, 224, 17, 95)
        style_center = xlwt.easyxf(
            'font:height 220;align: horiz center, vert center;border: left thin,right thin,top thin,bottom thin')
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
        sheet = workbook.add_sheet("TCO")
        # HEADER TABLE
        col = row = 0
        if self.procurement_ids:
            sheet.write(row, col, self.procurement_ids[0].section.name, style_center)
            col += 1
        sheet.write(row, col, 'Date', colorized)
        col += 1
        sheet.write(row, col, str(self.date), style_center)
        col += 1
        sheet.write(row, col, 'PO N°', colorized)
        col += 1
        sheet.write(row, col, self.name, style_center)

        # PRICE COMPARE TABLE
        row += 2
        col = 3
        for supplier in suppliers:
            sheet.write_merge(row, row, col, col + 1, supplier.name, teal)
            col += 2
        row += 1
        col = 0
        sheet.write(row, col, _('ITEM'), teal)
        col += 1
        sheet.write(row, col, _('LABEL'), teal)
        col += 1
        sheet.write(row, col, _('QUANTITY'), teal)
        col += 1

        for supplier in suppliers:
            sheet.write(row, col, _('UP'), teal)
            col += 1
            sheet.write(row, col, _('TOTAL'), teal)
            col += 1
        sheet.write_merge(row - 1, row, col, col, _('UP'), magenta)
        col += 1
        sheet.write_merge(row - 1, row, col, col, _('TOTAL'), magenta)
        item = 0
        for val in values:
            row += 1
            item += 1
            col = 0
            sheet.write(row, col, item, style_center)
            col += 1
            sheet.write(row, col, val['label'].name, style_center)
            col += 1
            sheet.write(row, col, val['qty'], style_center)
            col += 1
            for supplier in suppliers:
                price = '%.2f' % val[str(supplier.id)] if val[str(supplier.id)] > 0 else '/'
                total_price = '%.2f' % (val[str(supplier.id)] * val['qty']) if val[str(supplier.id)] else '/'
                style = colorized if val[str(supplier.id)] == val['best'] else style_center
                sheet.write(row, col, price, style)
                col += 1
                sheet.write(row, col, total_price, style)
                col += 1
            sheet.write(row, col, val['best'], style_center)
            col += 1
            sheet.write(row, col, val['best'] * val['qty'], style_center)
            col += 1
        if valuations:
            # FACTORS COMPARE TABLE
            row += 2
            col = 0
            sheet.write_merge(row, row + 1, col, col, _('Suppliers'), teal)
            col += 1
            sheet.write_merge(row, row, col, col + len(factors) - 1, _('Factors'), teal)
            col += len(factors)
            sheet.write_merge(row, row + 1, col, col, _('Global Mark'), magenta)
            col = 1
            row += 1
            for factor in factors:
                sheet.write(row, col, factor.valuation_factor_id.name, teal)
                col += 1
            for supplier in suppliers:
                if valuations.get(supplier.id):
                    col = 0
                    row += 1
                    style = colorized if valuations[supplier.id]['is_best'] else style_center
                    sheet.write(row, col, supplier.name, style)
                    col += 1
                    for factor in factors:
                        sheet.write(row, col, '%.2f' % valuations[supplier.id][factor.valuation_factor_id.id], style)
                        col += 1
                    sheet.write(row, col, '%.2f' % valuations[supplier.id]['global_mark'], style)
                    col += 1
        for i in range(0, max(len(suppliers) * 2 + 5, len(factors) + 2)):
            sheet.col(i).width = 256 * 15
        return workbook


class Fake(models.Model):
    _name = 'report.purchase_tco.tco_report.xlsx'
