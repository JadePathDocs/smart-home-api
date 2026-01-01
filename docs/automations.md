# Automations

Endpoints controlling automations for devices on the Smart Home system.

## Get automations

`GET /automations`

Returns a JSON object containing an `automations` array. Authentication not required.

### Sample request

```bash
curl -X GET 'http://127.0.0.1:8000/automations' \
  -H 'accept: application/json'
```

### Sample response

```json
{
  "automations": [
    {
      "id": 1,
      "name": "Sunset Lighting",
      "trigger": "sunset",
      "action": "turn on living room lights",
      "priority": 1,
      "enabled": true
    },
    {
      "id": 2,
      "name": "Morning Thermostat",
      "trigger": "7:00 AM weekdays",
      "action": "set temperature to 70°F",
      "priority": 0,
      "enabled": false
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
      <td colspan="2"><b>automations</b></td>
      <td>A collection of device automations.</td>
      <td>Array</td>
    </tr>
    <tr>
      <td></td>
      <td><b>id</b></td>
      <td>The system-assigned ID for the automation.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td></td>
      <td><b>name</b></td>
      <td>The name of the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>trigger</b></td>
      <td>The description of the trigger that runs the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>action</b></td>
      <td>The description of what the automation does.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>priority</b></td>
      <td>Assigned priority for the automation. Lower numbers are higher priority.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td></td>
      <td><b>enabled</b></td>
      <td>Whether the automation is enabled.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Get automation by ID

`GET /automations/{automation_id}`

Returns a JSON object containing details for a specified automation. `{automation_id}` is an integer. Authentication not required.

### Sample request

```bash
curl -X GET 'http://127.0.0.1:8000/automations/1' \
  -H 'accept: application/json'
```

### Sample response

```json
{
    "id": 1,
    "name": "Sunset Lighting",
    "trigger": "sunset",
    "action": "turn on living room lights",
    "priority": 0,
    "enabled": true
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
      <td><b>id</b></td>
      <td>The system-assigned ID for the automation.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>name</b></td>
      <td>The name of the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>trigger</b></td>
      <td>The description of the trigger that runs the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>action</b></td>
      <td>The description of what the automation does.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>priority</b></td>
      <td>Assigned priority for the automation. Lower numbers are higher priority.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>enabled</b></td>
      <td>Whether the automation is enabled.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Create an automation

`POST /automations`

Creates an automation scheme in the system.

### Sample request

```bash
curl -X POST 'http://127.0.0.1:8000/automations' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Turn off ceiling fan after two hours",
  "trigger": "Ceiling fan has been on for two hours",
  "action": "Deactivate ceiling fan",
  "priority": 1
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
      <td><b>name</b></td>
      <td>The name of the automation.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>trigger</b></td>
      <td>The description of the trigger.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>action</b></td>
      <td>The description of actions taken by the automation.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>priority</b></td>
      <td>Assigned priority for the automation. Lower numbers are higher priority.</td>
      <td>Integer</td>
      <td>Optional, default is 0</td>
    </tr>
  </tbody>
</table>

### Sample response

```json
{
    "id": 3,
    "name": "Turn off ceiling fan after two hours",
    "trigger": "Ceiling fan has been on for two hours",
    "action": "Deactivate ceiling fan",
    "priority": 1,
    "enabled": true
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
      <td><b>id</b></td>
      <td>A system-assigned ID for the automation.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>name</b></td>
      <td>The name of the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>trigger</b></td>
      <td>The description of the trigger that runs the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>action</b></td>
      <td>The description of actions taken by the automation.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>priority</b></td>
      <td>Assigned priority for the automation. Lower numbers are higher priority.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>enabled</b></td>
      <td>Whether the automation is active. Defaults to <code>true</code> after creation.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Delete an automation

`DELETE /automations/{automation_id}`

Deletes an automation from the system using a specified ID. `{automation_id}` is an integer.

Returns `204 No Content` on success with empty response body.

### Sample request

```bash
curl -X DELETE 'http://127.0.0.1:8000/automations/3' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
```

## Update automation

`PUT /automations/{automation_id}`

Enables or disables an automation. `{automation_id}` is an integer.

### Sample request

```bash
curl -X PUT 'http://127.0.0.1:8000/automations/3' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'Content-Type: application/json' \
  -d '{
  "enabled": false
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
      <td><b>enabled</b></td>
      <td>Whether the automation is enabled.</td>
      <td>Boolean</td>
      <td>Required</td>
    </tr>
  </tbody>
</table>

### Sample response

```json
{
    "id": 3,
    "enabled": false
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
      <td><b>id</b></td>
      <td>A system-assigned ID for the automation.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>enabled</b></td>
      <td>Whether the automation is currently enabled.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>
