# -*- coding: utf-8 -*-
from odoo import http

# class CancelTansfert(http.Controller):
#     @http.route('/cancel_tansfert/cancel_tansfert/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cancel_tansfert/cancel_tansfert/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cancel_tansfert.listing', {
#             'root': '/cancel_tansfert/cancel_tansfert',
#             'objects': http.request.env['cancel_tansfert.cancel_tansfert'].search([]),
#         })

#     @http.route('/cancel_tansfert/cancel_tansfert/objects/<model("cancel_tansfert.cancel_tansfert"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cancel_tansfert.object', {
#             'object': obj
#         })