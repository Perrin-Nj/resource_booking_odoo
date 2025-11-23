
INSERT INTO resource_type (id, name, description, create_date, write_date) VALUES
(1, 'Conference Room A', 'Large conference room with projector and whiteboard', NOW(), NOW()),
(2, 'Meeting Room B', 'Small meeting room for up to 8 people', NOW(), NOW()),
(3, 'Office Space', 'Dedicated office space with desk and chair', NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (1, 'BOOK-00001', 2, 1, 1, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (2, 'BOOK-00002', 2, 2, 2, 'pending', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (3, 'BOOK-00003', 3, 1, 3, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (4, 'BOOK-00004', 3, 3, 4, 'pending', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (5, 'BOOK-00005', 4, 2, 5, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, cancellation_reason, booking_date, create_date, write_date)
VALUES (6, 'BOOK-00006', 4, 1, 6, 'cancelled', 'Schedule conflict with team meeting', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (7, 'BOOK-00007', 5, 3, 7, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (8, 'BOOK-00008', 5, 2, 8, 'pending', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (9, 'BOOK-00009', 6, 1, 9, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, cancellation_reason, booking_date, create_date, write_date)
VALUES (10, 'BOOK-00010', 6, 3, 10, 'cancelled', 'Client cancelled appointment', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (11, 'BOOK-00011', 2, 2, 11, 'confirmed', NOW(), NOW(), NOW());

INSERT INTO resource_booking (id, name, user_id, resource_id, timeslot_id, status, booking_date, create_date, write_date)
VALUES (12, 'BOOK-00012', 3, 3, 12, 'pending', NOW(), NOW(), NOW());
