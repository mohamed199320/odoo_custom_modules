# -*- coding: utf-8 -*-
from odoo import http

# class MrpProcess(http.Controller):
#     @http.route('/mrp_process/mrp_process/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_process/mrp_process/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_process.listing', {
#             'root': '/mrp_process/mrp_process',
#             'objects': http.request.env['mrp_process.mrp_process'].search([]),
#         })

#     @http.route('/mrp_process/mrp_process/objects/<model("mrp_process.mrp_process"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_process.object', {
#             'object': obj
#         })