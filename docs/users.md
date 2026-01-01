# Users

Endpoints controlling user accounts for the Smart Home system.

## Get users

`GET /users`

Returns a JSON object containing a `users` array.

### Sample request

```bash
curl -X GET 'http://127.0.0.1:8000/users' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'accept: application/json'
```

### Sample response

```json
{
    "users": [
        {
            "user_id": 1,
            "username": "admin",
            "email": "admin@smarthome.local"
        },
        {
            "user_id": 2,
            "username": "ashley",
            "email": "ashley@example.com"
        }
    ]
}
```

#### Response definitions

<table>
  <thead>
    <tr>
      <th colspan="2">Response item</th>
      <th>Description</th>
      <th>Data type</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td colspan="2"><b>users</b></td>
      <td>A collection of user accounts.</td>
      <td>Array</td>
    </tr>
    <tr>
      <td></td>
      <td><b>user_id</b></td>
      <td>The system-assigned ID for the user.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td></td>
      <td><b>username</b></td>
      <td>The username for the account.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>email</b></td>
      <td>The user's email address.</td>
      <td>String</td>
    </tr>
  </tbody>
</table>

## Create a user

`POST /users`

Creates a user account. Authentication not required.

### Sample request

```bash
curl -X POST 'http://127.0.0.1:8000/users' \
  -H 'Content-Type: application/json' \
  -d '{
  "username": "Kim",
  "email": "kim@example.com",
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
      <td><b>email</b></td>
      <td>The user's email address.</td>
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
    "user_id": 3,
    "username": "Kim",
    "email": "kim@example.com"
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
      <td><b>user_id</b></td>
      <td>The system-assigned ID for the user.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>username</b></td>
      <td>The username for the account.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>email</b></td>
      <td>The user's email address.</td>
      <td>String</td>
  </tbody>
</table>

## Delete a user

`DELETE /users/{user_id}`

Deletes a user from the system using a specifed ID. `{user_id}` is an integer.

Returns `204 No Content` on success with empty response body.

### Sample request

```bash
curl -X DELETE 'http://127.0.0.1:8000/users/1' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
```
