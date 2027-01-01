#!/usr/bin/env python
###########################################################################
##                                                                       ##
## Copyrights Frederic Rodrigo 2026                                      ##
##                                                                       ##
## This program is free software: you can redistribute it and/or modify  ##
## it under the terms of the GNU General Public License as published by  ##
## the Free Software Foundation, either version 3 of the License, or     ##
## (at your option) any later version.                                   ##
##                                                                       ##
## This program is distributed in the hope that it will be useful,       ##
## but WITHOUT ANY WARRANTY; without even the implied warranty of        ##
## MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the         ##
## GNU General Public License for more details.                          ##
##                                                                       ##
## You should have received a copy of the GNU General Public License     ##
## along with this program.  If not, see <http://www.gnu.org/licenses/>. ##
##                                                                       ##
###########################################################################

from modules.OsmoseTranslation import T_
from .Analyser_Merge import Analyser_Merge_Point, SourcePyGeoAPI, GDAL, Load, Conflate, Select, Mapping


class Analyser_Merge_Cableway_ES(Analyser_Merge_Point):
    def __init__(self, config, logger = None):
        Analyser_Merge_Point.__init__(self, config, logger)
        self.def_class_missing_official(item = 8580, id = 1, level = 3, tags = ['merge', 'aerialway', 'fix:imagery'],
            title = T_('Cableway not integrated'))

        self.init(
            'https://www.idee.es/csw-codsi-idee/srv/spa/catalog.search#/metadata/spaign_IGR_Transporte',
            'Transporte (Enlace de cable transportador)',
            GDAL(SourcePyGeoAPI(
                'https://api-features.idee.es',
                'cablewaylink',
                config.polygon_id,
                properties=['nombre', 'tipo_cable'],
                attribution='Instituto Geográfico Nacional')),
            Load('geom'),
            Conflate(
                select = Select(
                    types = ['ways'],
                    tags = {'aerialway': None}),
                conflationDistance = 100,
                mapping = Mapping(
                    static1 = {"aerialway": "cable_car"},
                    static2 = {"source": self.source},
                    text = lambda tags, fields: {'en': ', '.join(filter(lambda value: value and value != 'None', [fields['nombre'], fields['tipo_cable'].split('/')[-1] if fields['tipo_cable'] else None]))} )))
