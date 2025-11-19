# -*- coding: utf-8 -*-
from odoo import http

# class MaintPiece(http.Controller):
#     @http.route('/maint_piece/maint_piece/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maint_piece/maint_piece/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maint_piece.listing', {
#             'root': '/maint_piece/maint_piece',
#             'objects': http.request.env['maint_piece.maint_piece'].search([]),
#         })

#     @http.route('/maint_piece/maint_piece/objects/<model("maint_piece.maint_piece"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maint_piece.object', {
#             'object': obj
#         })