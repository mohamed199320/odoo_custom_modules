# -*- coding: utf-8 -*-
from odoo import http

# class StockValue(http.Controller):
#     @http.route('/val_stock/val_stock/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/val_stock/val_stock/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('val_stock.listing', {
#             'root': '/val_stock/val_stock',
#             'objects': http.request.env['val_stock.val_stock'].search([]),
#         })

#     @http.route('/val_stock/val_stock/objects/<model("val_stock.val_stock"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('val_stock.object', {
#             'object': obj
#         })