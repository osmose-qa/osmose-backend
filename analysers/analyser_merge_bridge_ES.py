#!/usr/bin/env python
###########################################################################
##                                                                       ##
## Copyrights Frederic Rodrigo 2023                                      ##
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
from .Analyser_Merge import Analyser_Merge_Point, SourcePyGeoAPI, GeoJSON, Load_XY, Conflate, Select, Mapping


class Analyser_Merge_Bridge_ES(Analyser_Merge_Point):
    def __init__(self, config, logger = None):
        Analyser_Merge_Point.__init__(self, config, logger)
        self.def_class_missing_official(item = 8540, id = 1, level = 3, tags = ['merge', 'highway', 'fix:survey', 'fix:imagery'],
            title = T_('Bridge not integrated'))

        self.init(
            'https://www.idee.es/csw-codsi-idee/srv/spa/catalog.search#/metadata/spaignHIDROGRAFIA_IGR',
            'Hidrografía (Puentes)',
            GeoJSON(SourcePyGeoAPI(
                'https://api-features.idee.es',
                'crossing',
                config.polygon_id,
                cql_filter="tipo_cruced='Puente'",
                properties=['nombre'],
                attribution='Instituto Geográfico Nacional')),
            Load_XY('geom_x', 'geom_y'),
            Conflate(
                select = Select(
                    types = ['ways'],
                    tags = [
                        {'highway': True, 'bridge': True},
                        {'railway': True, 'bridge': True},
                        {'waterway': True, 'tunnel': True}] ),
                conflationDistance = 50,
                mapping = Mapping(
                    static1 = {'bridge': 'yes'},
                    static2 = {'source': self.source},
                    text = lambda tags, fields: {'en': ', '.join(filter(lambda x: x and x != 'None', [fields['nombre']]))} )))
