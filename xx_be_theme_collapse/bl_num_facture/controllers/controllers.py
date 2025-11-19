# -*- coding: utf-8 -*-
from odoo import http

# class BlNumFacture(http.Controller):
#     @http.route('/bl_num_facture/bl_num_facture/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/bl_num_facture/bl_num_facture/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('bl_num_facture.listing', {
#             'root': '/bl_num_facture/bl_num_facture',
#             'objects': http.request.env['bl_num_facture.bl_num_facture'].search([]),
#         })

#     @http.route('/bl_num_facture/bl_num_facture/objects/<model("bl_num_facture.bl_num_facture"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('bl_num_facture.object', {
#             'object': obj
#         })