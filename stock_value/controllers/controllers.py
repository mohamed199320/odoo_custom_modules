# -*- coding: utf-8 -*-
from odoo import http

# class StockValue(http.Controller):
#     @http.route('/stock_value/stock_value/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/stock_value/stock_value/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('stock_value.listing', {
#             'root': '/stock_value/stock_value',
#             'objects': http.request.env['stock_value.stock_value'].search([]),
#         })

#     @http.route('/stock_value/stock_value/objects/<model("stock_value.stock_value"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('stock_value.object', {
#             'object': obj
#         })