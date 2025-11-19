# -*- coding: utf-8 -*-
from odoo import http

# class MaintInterType(http.Controller):
#     @http.route('/maint_inter_type/maint_inter_type/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maint_inter_type/maint_inter_type/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maint_inter_type.listing', {
#             'root': '/maint_inter_type/maint_inter_type',
#             'objects': http.request.env['maint_inter_type.maint_inter_type'].search([]),
#         })

#     @http.route('/maint_inter_type/maint_inter_type/objects/<model("maint_inter_type.maint_inter_type"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maint_inter_type.object', {
#             'object': obj
#         })