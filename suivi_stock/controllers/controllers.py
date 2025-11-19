# -*- coding: utf-8 -*-
from odoo import http

# class SuiviStock(http.Controller):
#     @http.route('/suivi_stock/suivi_stock/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/suivi_stock/suivi_stock/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('suivi_stock.listing', {
#             'root': '/suivi_stock/suivi_stock',
#             'objects': http.request.env['suivi_stock.suivi_stock'].search([]),
#         })

#     @http.route('/suivi_stock/suivi_stock/objects/<model("suivi_stock.suivi_stock"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('suivi_stock.object', {
#             'object': obj
#         })