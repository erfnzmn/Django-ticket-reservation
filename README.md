A simple ticket reservation backend built with Django and Django REST Framework.
Includes JWT auth (SimpleJWT), transport listing (search/filter/order/pagination), booking (create/view/cancel).

Features
User registration API (/auth/register/)
JWT authentication (access + refresh tokens) (/auth/token/, /auth/token/refresh/)
Transport model and read-only API (/transport/) with:
pagination, search, filter, ordering
Booking API (/bookings/) for authenticated users:
create booking (prevents duplicate seat bookings)
list only the authenticated user’s bookings
cancel booking endpoint (/bookings/{id}/cancel/)
