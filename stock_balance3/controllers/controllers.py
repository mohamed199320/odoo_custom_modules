# -*- coding: utf-8 -*-
from odoo import http

# class StockBalance2(http.Controller):
#     @http.route('/stock_balance3/stock_balance3/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/stock_balance3/stock_balance3/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('stock_balance3.listing', {
#             'root': '/stock_balance3/stock_balance3',
#             'objects': http.request.env['stock_balance3.stock_balance3'].search([]),
#         })

#     @http.route('/stock_balance3/stock_balance3/objects/<model("stock_balance3.stock_balance3"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('stock_balance3.object', {
#             'object': obj
#         })