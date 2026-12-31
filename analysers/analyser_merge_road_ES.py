#!/usr/bin/env python
###########################################################################
##                                                                       ##
## Copyrights Frederic Rodrigo 2022                                      ##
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
from .Analyser_Merge import SourcePyGeoAPI, GDAL, Load, Select, Mapping
from .Analyser_Merge_Network import Analyser_Merge_Network, ConflateNetwork


class Analyser_Merge_Road_ES(Analyser_Merge_Network):
    def __init__(self, config, logger = None):
        Analyser_Merge_Network.__init__(self, config, logger)
        self.def_class_missing_official(item = 7170, id = 200, level = 3, tags = ['merge', 'highway', 'fix:survey', 'fix:imagery'],
            title = T_('Road not integrated'))

        self.init(
            'https://www.idee.es/csw-codsi-idee/srv/spa/catalog.search#/metadata/spaign_IGR_Transporte',
            'Transporte (Enlace de carretera)',
            GDAL(SourcePyGeoAPI(
                'https://api-features.idee.es',
                'roadlink',
                config.polygon_id,
                cql_filter="functionalclass IS NOT NULL",
                properties=['functionalclass', 'surfacecategory', 'formofway_href'],
                attribution='Instituto Geográfico Nacional'),
            ),
            Load('geom',
                table_name = 'road_es_' + config.options['country'].replace('-', '_')),
            ConflateNetwork(
                select = Select(
                    types = ['ways'],
                    tags = [{'highway': True}, {'abandoned:highway': True}, {'disused:highway': True}]),
                conflationDistance = 15,
                mapping = Mapping(
                    static1 = {'highway': 'road'},
                    static2 = {'source': self.source},
                    text = lambda tags, fields: {'en': ', '.join(filter(lambda x: x, [fields['functionalclass'], fields['formofway_href'].split('/')[-1], fields['surfacecategory']]))} )))
