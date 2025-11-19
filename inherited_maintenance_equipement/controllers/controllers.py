# -*- coding: utf-8 -*-
from odoo import http

# class InheritedMaintenanceEquipement(http.Controller):
#     @http.route('/inherited_maintenance_equipement/inherited_maintenance_equipement/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/inherited_maintenance_equipement/inherited_maintenance_equipement/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('inherited_maintenance_equipement.listing', {
#             'root': '/inherited_maintenance_equipement/inherited_maintenance_equipement',
#             'objects': http.request.env['inherited_maintenance_equipement.inherited_maintenance_equipement'].search([]),
#         })

#     @http.route('/inherited_maintenance_equipement/inherited_maintenance_equipement/objects/<model("inherited_maintenance_equipement.inherited_maintenance_equipement"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('inherited_maintenance_equipement.object', {
#             'object': obj
#         })