# -*- coding: utf-8 -*-
from odoo import http

# class CustomizedLayout2(http.Controller):
#     @http.route('/customized_layout2/customized_layout2/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/customized_layout2/customized_layout2/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('customized_layout2.listing', {
#             'root': '/customized_layout2/customized_layout2',
#             'objects': http.request.env['customized_layout2.customized_layout2'].search([]),
#         })

#     @http.route('/customized_layout2/customized_layout2/objects/<model("customized_layout2.customized_layout2"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('customized_layout2.object', {
#             'object': obj
#         })