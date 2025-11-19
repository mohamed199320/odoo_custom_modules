# -*- coding: utf-8 -*-
from odoo import http

# class CqPlaqueCalcule(http.Controller):
#     @http.route('/cq_plaque_calcule/cq_plaque_calcule/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cq_plaque_calcule/cq_plaque_calcule/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cq_plaque_calcule.listing', {
#             'root': '/cq_plaque_calcule/cq_plaque_calcule',
#             'objects': http.request.env['cq_plaque_calcule.cq_plaque_calcule'].search([]),
#         })

#     @http.route('/cq_plaque_calcule/cq_plaque_calcule/objects/<model("cq_plaque_calcule.cq_plaque_calcule"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cq_plaque_calcule.object', {
#             'object': obj
#         })