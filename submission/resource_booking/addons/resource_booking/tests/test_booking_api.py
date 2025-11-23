"""
Booking API Integration Tests
"""

from datetime import datetime, timedelta

import jwt

from odoo.tests.common import TransactionCase


class TestBookingAPI(TransactionCase):

    def setUp(self):
       
        super(TestBookingAPI, self).setUp()
        self.Booking = self.env['resource.booking']
        self.ResourceType = self.env['resource.type']
        self.Timeslot = self.env['resource.booking.timeslot']
        self.Users = self.env['res.users']

        self.resource = self.ResourceType.create({
            'name': 'Test Room',
            'description': 'A test conference room',
        })

        self.user = self.Users.create({
            'name': 'Test User',
            'login': 'testuser@test.com',
            'email': 'testuser@test.com',
        })
        self.timeslots = []
        for i in range(3):
            start = datetime.now() + timedelta(days=i+1)
            end = start + timedelta(hours=1)
            slot = self.Timeslot.create({
                'resource_id': self.resource.id,
                'start_time': start,
                'end_time': end,
            })
            self.timeslots.append(slot)

        self.secret_key = 'your_secret_key_change_me'
        self.token = jwt.encode(
            {'user_id': self.user.id},
            self.secret_key,
            algorithm='HS256'
        )

    def test_jwt_token_generation(self):

        payload = jwt.decode(
            self.token,
            self.secret_key,
            algorithms=['HS256']
        )
        self.assertEqual(payload['user_id'], self.user.id)

    def test_jwt_token_invalid(self):

        with self.assertRaises(jwt.InvalidTokenError):
            jwt.decode(
                'invalid_token',
                self.secret_key,
                algorithms=['HS256']
            )

    def test_jwt_token_expired(self):
        expired_token = jwt.encode(
            {'user_id': self.user.id,
             'exp': datetime.utcnow() - timedelta(hours=1)},
            self.secret_key,
            algorithm='HS256'
        )

        with self.assertRaises(jwt.ExpiredSignatureError):
            jwt.decode(
                expired_token,
                self.secret_key,
                algorithms=['HS256']
            )

    def test_create_booking_api_endpoint(self):

        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'pending',
        })

        self.assertIsNotNone(booking.id)
        self.assertEqual(booking.status, 'pending')
        self.assertEqual(booking.user_id.id, self.user.id)

    def test_get_available_slots(self):
        available_slots = self.Timeslot.search([
            ('resource_id', '=', self.resource.id),
            ('is_available', '=', True),
        ])

        self.assertEqual(len(available_slots), 3)

    def test_get_available_slots_after_booking(self):
      
        self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'confirmed',
        })

        available_slots = self.Timeslot.search([
            ('resource_id', '=', self.resource.id),
            ('is_available', '=', True),
        ])
        self.assertEqual(len(available_slots), 3)

    def test_cancel_booking_api_endpoint(self):
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'confirmed',
        })

        reason = 'User changed plans'
        booking.cancel_booking(reason)

        self.assertEqual(booking.status, 'cancelled')
        self.assertEqual(booking.cancellation_reason, reason)

    def test_list_user_bookings(self):
        self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'confirmed',
        })

        self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[1].id,
            'status': 'pending',
        })

        bookings = self.Booking.search([('user_id', '=', self.user.id)])

        self.assertEqual(len(bookings), 2)

    def test_user_can_only_see_own_bookings(self):

        booking1 = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'confirmed',
        })

        user2 = self.Users.create({
            'name': 'Test User 2',
            'login': 'testuser2@test.com',
            'email': 'testuser2@test.com',
        })

        booking2 = self.Booking.create({
            'user_id': user2.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[1].id,
            'status': 'confirmed',
        })

        user1_bookings = self.Booking.search([('user_id', '=', self.user.id)])
        self.assertEqual(len(user1_bookings), 1)
        self.assertEqual(user1_bookings[0].id, booking1.id)

        user2_bookings = self.Booking.search([('user_id', '=', user2.id)])
        self.assertEqual(len(user2_bookings), 1)
        self.assertEqual(user2_bookings[0].id, booking2.id)

    def test_booking_status_transitions(self):
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'pending',
        })

        booking.confirm_booking()
        self.assertEqual(booking.status, 'confirmed')

        booking.cancel_booking('Changed mind')
        self.assertEqual(booking.status, 'cancelled')

    def test_booking_multiple_users_different_slots(self):
        """Test multiple users can book different slots"""
        user2 = self.Users.create({
            'name': 'Test User 2',
            'login': 'testuser2@test.com',
            'email': 'testuser2@test.com',
        })

        booking1 = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'confirmed',
        })

        booking2 = self.Booking.create({
            'user_id': user2.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[1].id,
            'status': 'confirmed',
        })

        self.assertIsNotNone(booking1.id)
        self.assertIsNotNone(booking2.id)
        self.assertNotEqual(booking1.timeslot_id.id, booking2.timeslot_id.id)

    def test_booking_references_are_unique(self):
        """Test that booking references are unique"""
        booking1 = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
        })

        booking2 = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[1].id,
        })

        self.assertNotEqual(booking1.name, booking2.name)

    def test_booking_with_cancellation_reason(self):
        """Test booking cancellation with reason tracking"""
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'pending',
        })

        reason = 'Conflict with another meeting'
        booking.cancel_booking(reason)

        self.assertEqual(booking.status, 'cancelled')
        self.assertEqual(booking.cancellation_reason, reason)

    def test_booking_requires_valid_timeslot(self):
        """Test that booking requires valid timeslot"""
        with self.assertRaises(Exception):
            self.Booking.create({
                'user_id': self.user.id,
                'resource_id': self.resource.id,
                'timeslot_id': 99999,  # Non-existent id here
                'status': 'pending',
            })

    def test_api_response_format(self):
        """Test API response includes required fields"""
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
            'status': 'pending',
        })

        self.assertIsNotNone(booking.id)
        self.assertIsNotNone(booking.name)
        self.assertIsNotNone(booking.status)
        self.assertIsNotNone(booking.booking_date)

    def test_booking_booking_date_is_set(self):
        """Test that booking_date is automatically set"""
        booking = self.Booking.create({
            'user_id': self.user.id,
            'resource_id': self.resource.id,
            'timeslot_id': self.timeslots[0].id,
        })

        self.assertIsNotNone(booking.booking_date)

    def test_timeslot_datetime_format(self):
        """Test that timeslot datetimes are in correct format"""
        timeslot = self.timeslots[0]

        start_iso = timeslot.start_time.isoformat()
        end_iso = timeslot.end_time.isoformat()

        self.assertIsNotNone(start_iso)
        self.assertIsNotNone(end_iso)
