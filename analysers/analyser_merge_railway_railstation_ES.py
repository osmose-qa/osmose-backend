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


class Analyser_Merge_Railway_Railstation_ES(Analyser_Merge_Point):
    def __init__(self, config, logger = None):
        Analyser_Merge_Point.__init__(self, config, logger)
        self.def_class_missing_official(item = 8050, id = 10, level = 3, tags = ['merge', 'railway', 'fix:imagery'],
            title = T_('Railway station not integrated'))

        self.init(
            'https://www.idee.es/csw-codsi-idee/srv/spa/catalog.search#/metadata/spaign_IGR_Transporte',
            'Transporte (Nodo de estación ferroviaria)',
            GDAL(SourcePyGeoAPI(
                'https://api-features.idee.es',
                'railwaystationnode',
                config.polygon_id,
                cql_filter="use='passengers'",
                properties=['nombre'],
                attribution='Instituto Geográfico Nacional')),
            Load('geom'),
            Conflate(
                select = Select(
                    types = ['nodes', 'ways', 'relations'],
                    tags = [
                        {'railway': 'station'}, {'disused:railway': 'station'}, {'abandoned:railway': 'station'},
                        {'railway': 'halt'}, {'disused:railway': 'halt'}, {'abandoned:railway': 'halt'}]),
                conflationDistance = 200,
                mapping = Mapping(
                    static1 = {"railway": "station"},
                    static2 = {"source": self.source},
                    text = lambda tags, fields: {'en': ', '.join(filter(lambda value: value and value != 'None', [fields['nombre']]))} )))
