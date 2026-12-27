# -*- coding: utf-8 -*-
##############################################################################
#
#    Cybrosys Technologies Pvt. Ltd.
#
#    Copyright (C) 2023-TODAY Cybrosys Technologies(<https://www.cybrosys.com>).
#    Author: Mruthul Raj @cybrosys(odoo@cybrosys.com)
#
#    Fix vor sale-quotation templates, provided by Gammadata
#    Author Guenther Froestl
#    Copyright (C) 2025-TODAY Gammadata (<https://www.gammadata.de>)
#
#    You can modify it under the terms of the GNU AFFERO
#    GENERAL PUBLIC LICENSE (AGPL v3), Version 3.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU AFFERO GENERAL PUBLIC LICENSE (AGPL v3) for more details.
#
#    You should have received a copy of the GNU AFFERO GENERAL PUBLIC LICENSE
#    (AGPL v3) along with this program.
#    If not, see <http://www.gnu.org/licenses/>.
#
###############################################################################
{
    'name': 'Section Wise Subtotal',
    'version': '19.0.1.0.0',
    'category': 'Sales,Purchases',
    'summary': 'Section wise subtotal in purchase orders',
    'description': 'Shows the subtotal of a section in purchase orders. Quotations '
                   'and invoices show it without this module. Lines of quotation '
                   'templates without a description get the product name.',
    'author': 'Cybrosys Techno Solutions + Gammadata',
    'company': 'Cybrosys Techno Solutions + Gammadata',
    'maintainer': 'Cybrosys Techno Solutions + Gammadata',
    'website': 'https://www.cybrosys.com, https://www.gammadata.de',
    'depends': ['sale_management', 'purchase'],
    'data': [
        'views/purchase_order_views.xml',
    ],
    'assets': {
        'web.assets_tests': [
            'section_wise_subtotal/static/tests/tours/*.js',
        ],
    },
    'images': ['static/description/banner.jpg'],
    'license': 'AGPL-3',
    'installable': True,
    'application': False,
    'auto_install': False,
}
