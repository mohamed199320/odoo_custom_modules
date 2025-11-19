# -*- coding: utf-8 -*-
from odoo import http

# class UniqueLot(http.Controller):
#     @http.route('/unique_lot/unique_lot/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/unique_lot/unique_lot/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('unique_lot.listing', {
#             'root': '/unique_lot/unique_lot',
#             'objects': http.request.env['unique_lot.unique_lot'].search([]),
#         })

#     @http.route('/unique_lot/unique_lot/objects/<model("unique_lot.unique_lot"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('unique_lot.object', {
#             'object': obj
#         })