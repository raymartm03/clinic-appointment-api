# Clinic Appointment API

This project is a simple Clinic Appointment API built using FastAPI and Docker.


## Laboratory Context
This project was developed in an offline Windows 11 laboratory environment.

Python was not installed directly on the computer. The application was executed using Docker and
prebuilt Docker image named clinic-fastapi-base:1.0.


## Features
- Create clinic appointments
- View all appointments
- View one appointment
- Update appointment details
- Cancel appointments


## Technologies Used
- Python
- FastAPI
- Docker
- Git

## Authentication
This API includes a simple bearer-token authentication flow for appointment routes.

- Public endpoints:
  - `GET /`
  - `POST /login`
- Protected endpoints require the `Authorization: Bearer <token>` header:
  - `GET /me`
  - `GET /appointments`
  - `GET /appointments/{appointment_id}`
  - `POST /appointments`
  - `PUT /appointments/{appointment_id}`
  - `DELETE /appointments/{appointment_id}`

Test account:
- Username: `admin`
- Password: `clinic123`
- Token: `clinic-secret-token`

Note: This authentication method is simplified for lab purposes only. A production system should use secure password hashing, database-backed users, token expiration, HTTPS, and proper access control.


## Logout Explanation (Challenge 4)

### Why there is no explicit /logout endpoint in this application:
This API uses stateless HTTP Bearer token authentication. The backend application does not store a session state database in memory or track logged-in users on the server side. Because token validation is handled dynamically based on static predefined matches, the server cannot explicitly invalidate or destroy a token mid-flight. 

### How logout works in a production token-based system:
1. **Client-Side Management:** The client application (such as a web browser or mobile app) handles a logout request by completely deleting the stored token from its local environment (such as localStorage, sessionStorage, or secure cookies). Once the token is removed, the client can no longer execute any authenticated requests.
2. **Short Token Lifespans:** Tokens in a production system (like JSON Web Tokens or JWTs) are generated with a strict, short expiration timestamp. When that time window closes, the token becomes inherently useless and is rejected automatically by the framework.
3. **Token Blacklisting and Revocation Lists:** If a token must be invalidated immediately before its natural expiration timeline has passed, a production backend app saves the logged-out token signature to a high-speed, in-memory cache layer like Redis. Every single incoming API request checks the token against this blacklist registry, immediately dropping the connection with an HTTP 401 Unauthorized exception if a match is discovered.

## How to Run

docker compose up --build

Open http://localhost:8000/docs.
