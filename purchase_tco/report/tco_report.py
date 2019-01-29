# -*- coding: utf-8 -*-

from odoo import models, api


class TCOReport(models.AbstractModel):
    _name = 'report.purchase_tco.purchase_tco_report'

    @api.model
    def get_tco_values(self, data):
        purchase_orders = self.env['purchase.order'].browse(data.get('purchase_order_ids'))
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

    @api.model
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

    @api.model
    def calculate_valuations(self, data):
        purchase_orders = self.env['purchase.order'].browse(data.get('purchase_order_ids'))
        coefficients = self.env['tender.order'].browse(data.get('context').get('active_id')).mapped(
            'valuation_coefficient_ids')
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

    @api.model
    def _get_report_values(self, docids, data=None):
        products, suppliers, values = self.get_tco_values(data)
        factors, valuations = self.calculate_valuations(data)
        return {
            'doc_ids': docids,
            'docs': self.env['tender.order'].browse(self.env.context.get('active_id')),
            'values': values,
            'products': products,
            'suppliers': suppliers,
            'totals': self.calculate_totals(values),
            'valuations': valuations,
            'factors': factors,
            'company': self.env.user.company_id,
        }
