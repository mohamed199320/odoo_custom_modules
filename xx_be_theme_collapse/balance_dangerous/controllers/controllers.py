# -*- coding: utf-8 -*-
from odoo import http

# class BalanceNagerous(http.Controller):
#     @http.route('/balance_dangerous/balance_dangerous/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/balance_dangerous/balance_dangerous/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('balance_dangerous.listing', {
#             'root': '/balance_dangerous/balance_dangerous',
#             'objects': http.request.env['balance_dangerous.balance_dangerous'].search([]),
#         })

#     @http.route('/balance_dangerous/balance_dangerous/objects/<model("balance_dangerous.balance_dangerous"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('balance_dangerous.object', {
#             'object': obj
#         })