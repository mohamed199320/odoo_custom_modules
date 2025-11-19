# -*- coding: utf-8 -*-
from odoo import http

# class CqPlaque(http.Controller):
#     @http.route('/cq_plaque/cq_plaque/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cq_plaque/cq_plaque/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cq_plaque.listing', {
#             'root': '/cq_plaque/cq_plaque',
#             'objects': http.request.env['cq_plaque.cq_plaque'].search([]),
#         })

#     @http.route('/cq_plaque/cq_plaque/objects/<model("cq_plaque.cq_plaque"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cq_plaque.object', {
#             'object': obj
#         })