# Deployment Guide for Resource Booking Module

## Prerequisites

- **Docker** 20.10+ & **Docker Compose** 2.0+
- **PostgreSQL** 14+ (tested on 14 & 15, haven't tried 16 but should be fine)
- **Odoo** 18 Community Edition
- **Python** 3.8+ (for local debugging)
- **System**: 8GB RAM minimum (4GB will struggle), 2+ CPU cores, 20GB disk space

## Quick Start

```bash
# Clone repo
git clone <repository-url>
cd resource_booking

# Create .env file
cp .env.example .env  # Edit with your credentials

# Start containers
docker-compose up -d

# Access Odoo at http://localhost:8069
```

## Environment Configuration

Create `.env` in root directory:

```env
# Database
POSTGRES_DB=odoo_db
POSTGRES_USER=odoo_user
POSTGRES_PASSWORD=your_secure_password  # Change this!
POSTGRES_HOST=postgres

# Odoo
ODOO_DB=odoo_db
ODOO_USER=admin
ODOO_PASSWORD=your_admin_password
ODOO_PORT=8069

# App
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1
SECRET_KEY=generate_random_string_here

# Module specific
RESOURCE_BOOKING_ENABLED=True
MAX_BOOKING_DURATION=480
AUTO_CONFIRM_BOOKINGS=False

# Email (optional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USER=your-email@gmail.com
EMAIL_PASSWORD=app_specific_password
```

**Security**: Never commit .env to git. Use 40+ character passwords. For production, use AWS Secrets Manager or similar.

## Database Setup

PostgreSQL initializes automatically via `docker-compose up`. To verify:

```bash
docker ps | grep postgres  # Check if running
docker exec -it resource_booking_postgres_1 pg_isready -U odoo_user
```

Manual setup (if needed):
```bash
docker exec -it resource_booking_postgres_1 psql -U odoo_user -d odoo_db
# Then: CREATE DATABASE odoo_db; CREATE USER odoo_user WITH PASSWORD 'password';
# GRANT ALL PRIVILEGES ON DATABASE odoo_db TO odoo_user;
```

## Module Installation

1. Go to `http://localhost:8069` and login with admin credentials
2. Apps menu → "Update Apps List" (wait a minute or two)
3. Search "Resource Booking" → Install

**Via CLI** (if web UI fails):
```bash
docker exec -it resource_booking_odoo_1 odoo-bin -d odoo_db -i resource_booking --without-demo=all
docker restart resource_booking_odoo_1
```

## Testing

**Unit Tests**:
```bash
docker exec -it resource_booking_odoo_1 odoo-bin -d odoo_db --test-enable -i resource_booking
docker exec -it resource_booking_odoo_1 python -m pytest tests/test_booking.py -v
```

**Manual Checklist**:
- [ ] Create/book/cancel resources
- [ ] View calendar
- [ ] Email notifications sent
- [ ] Conflict detection works

**Check Logs**:
```bash
docker logs resource_booking_odoo_1  # Odoo logs
docker logs resource_booking_postgres_1  # DB logs
docker logs -f resource_booking_odoo_1  # Follow in real-time
```

## Troubleshooting

| Problem | Solution |
|---------|----------|
| **Docker won't start** | `sudo systemctl start docker` (Linux) or open Docker Desktop (Mac/Win). Check permissions: `docker ps` |
| **Port 8069/5432 in use** | `lsof -i :8069` to find process, `kill -9 <PID>` or change port in docker-compose.yml |
| **DB connection fails** | Verify .env credentials, check logs with `docker logs postgres_container`, recreate: `docker-compose down && docker-compose up -d` |
| **Module won't install** | Check logs `docker logs odoo_container`, try CLI install method, verify requirements.txt installed, restart container |
| **Slow performance** | Increase Docker RAM allocation, check DB queries, database indexing takes time on first run |
| **Out of disk** | `docker system prune -a` (removes unused images), check: `du -sh /var/lib/docker/` |
| **SSL errors (prod)** | Use nginx + Let's Encrypt, don't ignore certificate warnings, update before expiry |

## Production Deployment

**Infrastructure**:
- Separate Odoo and PostgreSQL servers (they compete for resources)
- Load balancer (nginx, HAProxy)
- SSD storage for database
- 8GB+ RAM, 2+ cores minimum

**Backups** (seriously, do this):
```bash
DATE=$(date +%Y%m%d_%H%M%S)
docker exec resource_booking_postgres_1 pg_dump -U odoo_user odoo_db > backup_$DATE.sql
aws s3 cp backup_$DATE.sql s3://your-bucket/backups/
```
- Daily automated backups
- Test restore monthly
- Keep 30+ days history

**Security**:
1. Change default credentials immediately
2. Use 40+ character passwords
3. Enable SSL/TLS (Let's Encrypt free)
4. Restrict DB port to app servers only
5. Regular security updates
6. Never set DEBUG=True in production

**Deployment**:
```bash
# Test on staging first
git pull origin main
docker exec resource_booking_odoo_1 odoo-bin -d odoo_db -u resource_booking
docker-compose up -d --no-deps --build resource_booking_odoo_1

# Verify: check logs, test functionality, monitor metrics
```

**Rollback**:
```bash
docker exec -i resource_booking_postgres_1 psql -U odoo_user odoo_db < backup_<date>.sql
git checkout <previous_tag>
docker-compose down && docker-compose up -d
```

## Final Notes

- Keep system updated
- Document custom configs
- Use dev → staging → prod pipeline
- Test before production push
- Read logs, they tell you what's wrong
- Coffee recommended for debugging

Good luck! 🚀
