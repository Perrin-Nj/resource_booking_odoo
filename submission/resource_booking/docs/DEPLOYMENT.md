# Deployment Guide for Resource Booking Module

## Prerequisites

- Docker and Docker Compose installed on your machine.
- Access to a PostgreSQL database (version 14 or higher).
- Odoo 18 Community Edition.

## Deployment Steps

1. **Clone the Repository**

   Clone the repository containing the Resource Booking module:

   ```bash
   git clone <repository-url>
   cd resource_booking
   ```

2. **Set Up Docker Environment**

   Create a `.env` file in the root directory to define environment variables for your Docker containers. Here’s an example:

   ```env
   POSTGRES_DB=odoo_db
   POSTGRES_USER=odoo_user
   POSTGRES_PASSWORD=odoo_password
   ODOO_DB=odoo_db
   ODOO_USER=odoo_user
   ODOO_PASSWORD=odoo_password
   ```

3. **Configure Docker Compose**
   The `docker-compose.yml` file is already set up
4. **Start the Containers**

   ```bash
   docker-compose up -d
   ```

5. **Access Odoo**

  Access Odoo by navigating to `http://localhost:8069` in your web browser.

6. **Install the Resource Booking Module**

   - Log in to Odoo with the admin credentials.
   - Go to the Apps menu and click on "Update Apps List."
   - Search for "Resource Booking" and click "Install."
