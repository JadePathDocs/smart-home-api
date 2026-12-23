# smart-home-api

This repo hosts API documentation based on a mock smart home API. While many values are hard-coded for demonstration purposes, sample curl commands provided in the documentation can be run against live code under [FastAPI](https://fastapi.tiangolo.com) with the [Pydantic](https://docs.pydantic.dev) library.

## Getting started

**smart-home-api** manages a set of devices in a home for remote access, along with automations that can be run on them. This is a REST API that uses JSON and token authentication. All API responses with response bodies are in JSON format.

### Authentication

Start by creating a user account at this endpoint:

`POST /users`

Set your `Content-Type` header to `application/json` to identify your request format, and provide a username, email address, and password.

Example curl command:

```bash
curl -X POST 'http://127.0.0.1:8000/users' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "username",
  "email": "email@domain.com",
  "password": "password"
}'
```

Then, login at this endpoint:

`POST /auth/login`

Provide your username and password in the request body:

```bash
curl -X POST 'http://127.0.0.1:8000/auth/login' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "username",  
  "password": "password"
}'
```

The response will return your access token.

### Creating a device

The next step is creating a device at:

`POST /devices`

Set your authorization header: `Authorization: Bearer YOUR_TOKEN_HERE`

Provide the name, type of device, and location in the string fields in your request body.

```bash
curl -X POST 'http://127.0.0.1:8000/devices' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Device name here",
  "device_type": "Device type here",
  "location": "Device location here"
}'
```

The response will return a system-assigned ID for the device. Verify this at:

`GET /devices/{device_id}`

`device_id`, an integer value, is the ID of the device to verify. Authentication is not required for this endpoint. For example:

```bash
curl -X GET 'http://127.0.0.1:8000/devices/1'
```

A successful query will return the device's information, including whether it is currently active.

Sample response:

```json
{
  "id": 1,
  "name": "Living Room Light",
  "device_type": "light",
  "location": "Living Room",
  "is_active": true
}
```

### Error handling

To see expected responses from the API, and for assistance in troubleshooting, please see the [HTTP Status Codes](docs/statusCodes.md) page.

### Endpoint documentation

* [Devices](docs/devices.md)
* [Automations](docs/automations.md)
* [Users](docs/users.md)
* [Authentication](docs/auth.md)
