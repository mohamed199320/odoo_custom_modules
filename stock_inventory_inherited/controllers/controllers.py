# -*- coding: utf-8 -*-
from odoo import http

# class StockInventoryInherited(http.Controller):
#     @http.route('/stock_inventory_inherited/stock_inventory_inherited/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/stock_inventory_inherited/stock_inventory_inherited/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('stock_inventory_inherited.listing', {
#             'root': '/stock_inventory_inherited/stock_inventory_inherited',
#             'objects': http.request.env['stock_inventory_inherited.stock_inventory_inherited'].search([]),
#         })

#     @http.route('/stock_inventory_inherited/stock_inventory_inherited/objects/<model("stock_inventory_inherited.stock_inventory_inherited"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('stock_inventory_inherited.object', {
#             'object': obj
#         })