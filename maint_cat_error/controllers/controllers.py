# -*- coding: utf-8 -*-
from odoo import http

# class MaintCatError(http.Controller):
#     @http.route('/maint_cat_error/maint_cat_error/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/maint_cat_error/maint_cat_error/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('maint_cat_error.listing', {
#             'root': '/maint_cat_error/maint_cat_error',
#             'objects': http.request.env['maint_cat_error.maint_cat_error'].search([]),
#         })

#     @http.route('/maint_cat_error/maint_cat_error/objects/<model("maint_cat_error.maint_cat_error"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('maint_cat_error.object', {
#             'object': obj
#         })