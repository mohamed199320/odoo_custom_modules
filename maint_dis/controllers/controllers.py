# -*- coding: utf-8 -*-
from odoo import http

# class MaintDis(http.Controller):
#     @http.route('/maint_dis/maint_dis/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maint_dis/maint_dis/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maint_dis.listing', {
#             'root': '/maint_dis/maint_dis',
#             'objects': http.request.env['maint_dis.maint_dis'].search([]),
#         })

#     @http.route('/maint_dis/maint_dis/objects/<model("maint_dis.maint_dis"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maint_dis.object', {
#             'object': obj
#         })