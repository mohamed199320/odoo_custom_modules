# -*- coding: utf-8 -*-
from odoo import http

# class BackStatInvoiceAacount(http.Controller):
#     @http.route('/back_stat_invoice_aacount/back_stat_invoice_aacount/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/back_stat_invoice_aacount/back_stat_invoice_aacount/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('back_stat_invoice_aacount.listing', {
#             'root': '/back_stat_invoice_aacount/back_stat_invoice_aacount',
#             'objects': http.request.env['back_stat_invoice_aacount.back_stat_invoice_aacount'].search([]),
#         })

#     @http.route('/back_stat_invoice_aacount/back_stat_invoice_aacount/objects/<model("back_stat_invoice_aacount.back_stat_invoice_aacount"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('back_stat_invoice_aacount.object', {
#             'object': obj
#         })