# Auth

Endpoints for logging in and out of the system.

## Login

`POST /auth/login`

Logs in a user with a valid username and password.

### Sample request

```bash
curl -X POST 'http://127.0.0.1:8000/auth/login' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "Kim",  
  "password": "hunter2"
}'
```

#### Request body schema

<table>
  <thead>
    <tr>
      <th>Request item</th>
      <th>Description</th>
      <th>Data type</th>
      <th>Notes</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>username</b></td>
      <td>The username for the account.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>password</b></td>
      <td>The password for the account.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
  </tbody>
</table>

### Sample response

```json
{
    "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9",
    "user_id": 1,
    "username": "Kim"
}
```

#### Response definitions

<table>
  <thead>
    <tr>
      <th>Response item</th>
      <th>Description</th>
      <th>Data type</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>token</b></td>
      <td>An access token assigned to the user.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>user_id</b></td>
      <td>The system-assigned ID for the user.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>username</b></td>
      <td>The username for the account.</td>
      <td>String</td>
    </tr>
  </tbody>
</table>

## Logout

`POST /auth/logout`

Logs a user out of the system.

Returns `200 OK` on success with empty response body.

### Sample request

```bash
curl -X POST 'http://127.0.0.1:8000/auth/logout' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
```
