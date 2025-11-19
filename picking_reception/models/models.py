# -*- coding: utf-8 -*-

#from odoo.report import report_sxw
from odoo import api, models, fields
import  pdb

"""
class example_report_parser(report_sxw.rml_parse):

    def __init__(self, cr, uid, name, context):
        super(example_report_parser, self).__init__(cr, uid, name, context=context)

        self.localcontext.update({
            'select_value': self._selection_value,
            'get_colis': self._get_colis,
            'get_vrac': self._get_vrac,

        })

    def _selection_value(self):
        return 10


    def _get_colis(self,qty,coli):
        if coli==0:
            return 'NA'
        nbrcoli = int(qty/coli)
        s=str(nbrcoli) + str('x') + str(coli)
        return s

    def _get_vrac(self,qty,coli):
        if coli==0:
            return 'NA'
        vrac= qty - (int(qty/coli)*coli)
        return vrac


class report_test1_parser(models.AbstractModel):
    _name = 'report.picking_reception.reception_mp'
    _inherit = 'report.abstract_report'
    _template = 'picking_reception.reception_mp'
    _wrapped_report_class = example_report_parser
"""
