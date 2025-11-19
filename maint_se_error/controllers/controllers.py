# -*- coding: utf-8 -*-
from odoo import http

# class MaintSeError(http.Controller):
#     @http.route('/maint_se_error/maint_se_error/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maint_se_error/maint_se_error/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maint_se_error.listing', {
#             'root': '/maint_se_error/maint_se_error',
#             'objects': http.request.env['maint_se_error.maint_se_error'].search([]),
#         })

#     @http.route('/maint_se_error/maint_se_error/objects/<model("maint_se_error.maint_se_error"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maint_se_error.object', {
#             'object': obj
#         })