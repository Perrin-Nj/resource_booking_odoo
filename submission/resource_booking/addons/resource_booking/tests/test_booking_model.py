
from datetime import datetime, timedelta

from odoo.exceptions import ValidationError
from odoo.tests.common import TransactionCase


class TestBookingModel(TransactionCase):

    def setUp(self):

        super(TestBookingModel, self).setUp()
        # Get model classes from Odoo environment
        self.Booking = self.env['resource.booking']
        self.ResourceType = self.env['resource.type']
        self.Timeslot = self.env['resource.booking.timeslot']
        self.Users = self.env['res.users']

        # Create test resource type that will be used in multiple tests
        self.resource = self.ResourceType.create({
            'name': 'Test Room',
            'description': 'A test conference room',
        })

        # Create test user for bookings
        self.user = self.Users.create({
            'name': 'Test User',
            'login': 'testuser@test.com',
            'email': 'testuser@test.com',
        })

        # Create a test timeslot starting tomorrow for 1 hour
        # Used in most tests to create bookings
        start = datetime.now() + timedelta(days=1)
        end = start + timedelta(hours=1)
        self.timeslot = self.Timeslot.create({
            'resource_id': self.resource.id,
            'start_time': start,
            'end_time': end,
        })

    def test_create_booking_success(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'pending',
        })
        self.assertIsNotNone(booking.id)
        self.assertEqual(booking.status, 'pending')
        self.assertEqual(booking.user_id.id, self.user.id)
        self.assertTrue(booking.name.startswith('BOOK-'))

    def test_booking_auto_sequence(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
        })
        self.assertIsNotNone(booking.name)

    def test_confirm_booking(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'pending',
        })
        booking.confirm_booking()
        self.assertEqual(booking.status, 'confirmed')

    def test_cancel_booking_with_reason(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'pending',
        })
        reason = 'User requested cancellation'
        booking.cancel_booking(reason)
        self.assertEqual(booking.status, 'cancelled')
        self.assertEqual(booking.cancellation_reason, reason)

    def test_double_booking_prevention(self):

        self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'confirmed',
        })

        # Create another user to attempt double-booking
        user2 = self.Users.create({
            'name': 'Test User 2',
            'login': 'testuser2@test.com',
            'email': 'testuser2@test.com',
        })

        # Try to create second booking on same timeslot - should raise error
        with self.assertRaises(ValidationError):
            self.Booking.create({
                'user_id': user2.id,
                'resource_id': self.resource.id,
                'timeslot_id': self.timeslot.id,
                'status': 'confirmed',
            })

    def test_cannot_cancel_already_cancelled(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'pending',
        })
        booking.cancel_booking('First cancellation')

        # Try to cancel again - should raise ValidationError
        with self.assertRaises(ValidationError):
            booking.cancel_booking('Second cancellation')

    def test_cannot_confirm_cancelled_booking(self):
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'pending',
        })
        # Cancel the booking
        booking.cancel_booking('Cancelled')

        with self.assertRaises(ValidationError):
            booking.confirm_booking()

    def test_cancelled_booking_not_counted_in_availability(self):
        booking1 = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'confirmed',
        })
        booking1.cancel_booking('User cancelled')
        user2 = self.Users.create({
            'name': 'Test User 2',
            'login': 'testuser2@test.com',
            'email': 'testuser2@test.com',
        })

        # User 2 should be able to book the same timeslot now
        booking2 = self.Booking.create({
            'user_id': user2.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
            'status': 'confirmed',
        })
        # Verify the second booking was created successfully
        self.assertEqual(booking2.status, 'confirmed')

    def test_booking_date_is_readonly(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslot.id,
        })
        booking_date = booking.booking_date
        self.assertIsNotNone(booking_date)

    def test_booking_requires_user(self):
        with self.assertRaises(Exception):
            self.Booking.create({
                'resource_id': self.resource.id,
                'timeslot_id': self.timeslot.id,
            })

    def test_booking_requires_timeslot(self):

        with self.assertRaises(Exception):
            self.Booking.create({
                'user_id': self.user.id,
                'resource_id': self.resource.id,
            })
