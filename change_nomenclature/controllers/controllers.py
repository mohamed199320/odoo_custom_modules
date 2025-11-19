# -*- coding: utf-8 -*-
from odoo import http

# class ChangeNomenclature(http.Controller):
#     @http.route('/change_nomenclature/change_nomenclature/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/change_nomenclature/change_nomenclature/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('change_nomenclature.listing', {
#             'root': '/change_nomenclature/change_nomenclature',
#             'objects': http.request.env['change_nomenclature.change_nomenclature'].search([]),
#         })

#     @http.route('/change_nomenclature/change_nomenclature/objects/<model("change_nomenclature.change_nomenclature"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('change_nomenclature.object', {
#             'object': obj
#         })