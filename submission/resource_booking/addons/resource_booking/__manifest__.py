{
    "name": "Resource Booking By Perrin Njietche",
    "version": "1.0.0",
    "category": "Services",
    "summary": "Module for booking resources with time slots.",
    "description": "This module allows users to book resources based on available time slots. It includes features for managing resource types, bookings, and provides a REST API for integration.",
    "author": "Perrin Njietche",
    "website": "TO BE BUILT LATER ON",
    "license": "LGPL-3",
    "depends": [
        "base",
        "web"
    ],
    "data": [
        "security/ir.model.access.csv",
        "security/security.xml",
        "data/ir_sequence_data.xml",
        "data/resource_type_data.xml",
        "views/booking_views.xml",
        "views/resource_type_views.xml",
        "views/menus.xml"
    ],
    "installable": True,
    "application": True,
    "auto_install": False,
    "sequence": 10,
}
