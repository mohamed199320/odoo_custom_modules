# -*- coding: utf-8 -*-
from odoo import http

# class PickingLiberation(http.Controller):
#     @http.route('/picking_liberation/picking_liberation/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/picking_liberation/picking_liberation/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('picking_liberation.listing', {
#             'root': '/picking_liberation/picking_liberation',
#             'objects': http.request.env['picking_liberation.picking_liberation'].search([]),
#         })

#     @http.route('/picking_liberation/picking_liberation/objects/<model("picking_liberation.picking_liberation"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('picking_liberation.object', {
#             'object': obj
#         })