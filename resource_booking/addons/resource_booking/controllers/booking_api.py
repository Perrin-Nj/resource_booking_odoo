import json
import os

import jwt

from odoo import http
from odoo.http import request
from odoo.exceptions import AccessError, ValidationError


class BookingAPI(http.Controller):
    JWT_SECRET = (
        os.environ.get(
            "JWT_SECRET",
            """89WJUWK/o6Jos6MbRxlVkCBlBg9Nnq2hX1cS0Hp2J4
        izrNMzwgIs5KBTFVem1THy9vNf+XIy3AO3Ma2qjw1CKg==
        """,
        )
        .replace("\n", "")
        .strip()
    )

    @http.route(
        "/api/booking/available_slots",
        type="json",
        auth="none",
        methods=["GET"],
        csrf=False,
    )
    def get_available_slots(self, **kwargs):

        try:
            self._authenticate_request()
            resource_id = request.params.get("resource_id")
            if not resource_id:
                return
            {"status": "error", "message": "resource_id is required"}

            Timeslot = request.env["resource.booking.timeslot"]
            slots = Timeslot.search(
                [
                    ("resource_id", "=", int(resource_id)),
                    ("is_available", "=", True),
                ]
            )

            available_slots = []
            for slot in slots:
                available_slots.append(
                    {
                        "id": slot.id,
                        "start_time": (
                            slot.start_time.isoformat() if slot.start_time
                            else None
                        ),
                        "end_time": (
                            slot.end_time.isoformat() if slot.end_time
                            else None
                        ),
                        "resource_id": slot.resource_id.id,
                        "resource_name": slot.resource_id.name,
                    }
                )

            return {"status": "success", "available_slots": available_slots}
        except AccessError as e:
            return {"status": "error", "message": str(e)}, 401

    @http.route(
        "/api/booking/create", type="json",
        auth="none", methods=["POST"], csrf=False
    )
    def create_booking(self, **kwargs):

        try:
            user_id = self._authenticate_request()
            data = (
                request.get_json_data()
                if hasattr(request, "get_json_data")
                else json.loads(request.httprequest.data)
            )

            timeslot_id = data.get("timeslot_id")
            if not timeslot_id:
                return {"status": "error", "message": "timeslot_id is required"
                        }

            Booking = request.env["resource.booking"]
            booking = Booking.create(
                {
                    "user_id": user_id,
                    "timeslot_id": int(timeslot_id),
                    "resource_id": request.env["resource.booking.timeslot"]
                    .browse(int(timeslot_id))
                    .resource_id.id,
                    "status": "pending",
                }
            )

            return {
                "status": "success",
                "booking_id": booking.id,
                "booking_reference": booking.name,  # auto generated
                "message": "Booking created successfully",
            }
        except AccessError as e:
            return {"status": "error", "message": str(e)}, 401
        except ValidationError as e:
            return {"status": "error", "message": str(e)}, 400
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error creating booking: {str(e)}",
            }, 500

    @http.route(
        "/api/booking/cancel", type="json",
        auth="none", methods=["POST"], csrf=False
    )
    def cancel_booking(self, **kwargs):
        try:
            user_id = self._authenticate_request()

            data = (
                request.get_json_data()
                if hasattr(request, "get_json_data")
                else json.loads(request.httprequest.data)
            )

            booking_id = data.get("booking_id")
            reason = data.get("reason", "")

            if not booking_id:
                return {"status": "error", "message": "booking_id is required"}

            Booking = request.env["resource.booking"]
            booking = Booking.browse(int(booking_id))

            if not booking.exists():
                return {"status": "error", "message": "Booking not found"}, 404

            # Regular users cannot cancel bookings of others
            if booking.user_id.id != user_id and not request.env.user.has_group(
                "base.group_system"
            ):
                return {"status": "error", "message": "Permission denied"}, 403

            booking.cancel_booking(reason)

            return {"status": "success",
                    "message": "Booking cancelled successfully"}
        except AccessError as e:
            return {"status": "error", "message": str(e)}, 401
        except ValidationError as e:
            return {"status": "error", "message": str(e)}, 400
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error cancelling booking: {str(e)}",
            }, 500

    @http.route(
        "/api/booking/my_bookings",
        type="json",
        auth="none",
        methods=["GET"],
        csrf=False,
    )
    def list_user_bookings(self, **kwargs):

        try:
            user_id = self._authenticate_request()

            Booking = request.env["resource.booking"]
            bookings = Booking.search([("user_id", "=", user_id)])

            user_bookings = []
            # Formatting bookings data
            for booking in bookings:
                user_bookings.append(
                    {
                        "id": booking.id,
                        "name": booking.name,
                        "resource": booking.resource_id.name,
                        "status": booking.status,
                        "start_time": (
                            booking.timeslot_id.start_time.isoformat()
                            if booking.timeslot_id.start_time
                            else None
                        ),
                        "end_time": (
                            booking.timeslot_id.end_time.isoformat()
                            if booking.timeslot_id.end_time
                            else None
                        ),
                        "booking_date": (
                            booking.booking_date.isoformat()
                            if booking.booking_date
                            else None
                        ),
                    }
                )

            return {"status": "success", "my_bookings": user_bookings}
        except AccessError as e:
            return {"status": "error", "message": str(e)}, 401
        except Exception as e:
            return {
                "status": "error",
                "message": f"Error retrieving bookings: {str(e)}",
            }, 500

    def _authenticate_request(self):

        auth_header = request.httprequest.headers.get("Authorization")
        if not auth_header.startswith("Bearer "):
            raise AccessError("Missing or invalid Authorization header")

        # Token extraction
        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, self.JWT_SECRET, algorithms=["HS256"])
            return payload.get("user_id")
        except jwt.ExpiredSignatureError:
            raise AccessError("Token expired")
        except jwt.InvalidTokenError as e:
            raise AccessError(f"Invalid token: {str(e)}")
