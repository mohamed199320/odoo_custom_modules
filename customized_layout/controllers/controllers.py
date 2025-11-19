# -*- coding: utf-8 -*-
from odoo import http

# class CustomizedLayout(http.Controller):
#     @http.route('/customized_layout/customized_layout/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/customized_layout/customized_layout/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('customized_layout.listing', {
#             'root': '/customized_layout/customized_layout',
#             'objects': http.request.env['customized_layout.customized_layout'].search([]),
#         })

#     @http.route('/customized_layout/customized_layout/objects/<model("customized_layout.customized_layout"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('customized_layout.object', {
#             'object': obj
#         })