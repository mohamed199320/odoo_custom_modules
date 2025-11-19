# -*- coding: utf-8 -*-
from odoo import http

# class ProcedureInherited(http.Controller):
#     @http.route('/procedure_inherited/procedure_inherited/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/procedure_inherited/procedure_inherited/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('procedure_inherited.listing', {
#             'root': '/procedure_inherited/procedure_inherited',
#             'objects': http.request.env['procedure_inherited.procedure_inherited'].search([]),
#         })

#     @http.route('/procedure_inherited/procedure_inherited/objects/<model("procedure_inherited.procedure_inherited"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('procedure_inherited.object', {
#             'object': obj
#         })