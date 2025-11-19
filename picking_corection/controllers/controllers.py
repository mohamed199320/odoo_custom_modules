# -*- coding: utf-8 -*-
from odoo import http

# class PickingCorection(http.Controller):
#     @http.route('/picking_corection/picking_corection/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/picking_corection/picking_corection/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('picking_corection.listing', {
#             'root': '/picking_corection/picking_corection',
#             'objects': http.request.env['picking_corection.picking_corection'].search([]),
#         })

#     @http.route('/picking_corection/picking_corection/objects/<model("picking_corection.picking_corection"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('picking_corection.object', {
#             'object': obj
#         })