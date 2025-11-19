# -*- coding: utf-8 -*-
from odoo import http

# class MrpSlectError(http.Controller):
#     @http.route('/mrp_slect_error/mrp_slect_error/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_slect_error/mrp_slect_error/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_slect_error.listing', {
#             'root': '/mrp_slect_error/mrp_slect_error',
#             'objects': http.request.env['mrp_slect_error.mrp_slect_error'].search([]),
#         })

#     @http.route('/mrp_slect_error/mrp_slect_error/objects/<model("mrp_slect_error.mrp_slect_error"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_slect_error.object', {
#             'object': obj
#         })