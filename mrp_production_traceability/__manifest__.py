# -*- coding: utf-8 -*-
{
    "name": "MRP Production Traceability",
    "version": "12.0.1.1.0",
    "author": "OdooMRP team,"
              "AvanzOSC,"
              "Serv. Tecnol. Avanzados - Pedro M. Baeza",
    "website": "http://www.odoomrp.com",
    "category": "Manufacturing",
    "license": "AGPL-3",
    "contributors": [
        "Pedro M. Baeza <pedro.baeza@serviciosbaeza.com>",
        "Ana Juaristi <anajuaristi@avanzosc.es>",
        "Daniel Campos <danielcampos@avanzosc.es>",
        "Alfredo de la Fuente <alfredodelafuente@avanzosc.es>",
    ],
    "depends": [
        "mrp",
        "mrp_pharm",
    ],
    "data": [

        "security/ir.model.access.csv",
        "views/track_lot_view.xml",
        "views/stock_move_view.xml",
    ],
    "installable": True,
}
