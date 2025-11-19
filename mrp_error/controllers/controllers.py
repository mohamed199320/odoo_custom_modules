# -*- coding: utf-8 -*-
from odoo import http

# class MrpError(http.Controller):
#     @http.route('/mrp_error/mrp_error/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_error/mrp_error/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_error.listing', {
#             'root': '/mrp_error/mrp_error',
#             'objects': http.request.env['mrp_error.mrp_error'].search([]),
#         })

#     @http.route('/mrp_error/mrp_error/objects/<model("mrp_error.mrp_error"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_error.object', {
#             'object': obj
#         })