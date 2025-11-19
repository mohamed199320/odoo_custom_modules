# -*- coding: utf-8 -*-
from odoo import http

# class NumBcClient(http.Controller):
#     @http.route('/num_bc_client/num_bc_client/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/num_bc_client/num_bc_client/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('num_bc_client.listing', {
#             'root': '/num_bc_client/num_bc_client',
#             'objects': http.request.env['num_bc_client.num_bc_client'].search([]),
#         })

#     @http.route('/num_bc_client/num_bc_client/objects/<model("num_bc_client.num_bc_client"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('num_bc_client.object', {
#             'object': obj
#         })