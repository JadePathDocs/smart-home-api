# Devices

Endpoints controlling the devices that the Smart Home system operates.

## Get devices

`GET /devices`

Returns a JSON object containing a `devices` array. Authentication not required.

### Sample request

```bash
curl -X GET 'http://127.0.0.1:8000/devices' \
  -H 'accept: application/json'
```

### Sample response

```json
{
  "devices": [
      {
        "id": 1, 
        "name": "Living Room Light", 
        "device_type": "light", 
        "location": null,
        "is_active": true
      },
      {
        "id": 2, 
        "name": "Bedroom Thermostat", 
        "device_type": "thermostat", 
        "location": "Bedroom",
        "is_active": false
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
      <td colspan="2"><b>devices</b></td>
      <td>A collection of devices.</td>
      <td>Array</td>
    </tr>
    <tr>
      <td></td>
      <td><b>id</b></td>
      <td>The system-assigned ID for the device.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td></td>
      <td><b>name</b></td>
      <td>The name of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>device_type</b></td>
      <td>The description of the type of home device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>location</b></td>
      <td>The location of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td></td>
      <td><b>is_active</b></td>
      <td>Whether the device is active.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Get device by ID

`GET /devices/{device_id}`

Returns a JSON object containing details for a specified device. `{device_id}` is an integer. Authentication not required.

### Sample request

```bash
curl -X GET 'http://127.0.0.1:8000/devices/3' \
  -H 'accept: application/json'
```

### Sample response

```json
{
  "id": 3,
  "name": "Living Room Light",
  "device_type": "light",
  "location": "Living Room",
  "is_active": true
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
      <td>The system-assigned ID for the device.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>name</b></td>
      <td>The name of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>device_type</b></td>
      <td>The description of the type of home device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>location</b></td>
      <td>The location of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>is_active</b></td>
      <td>Whether the device is active.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Create a device

`POST /devices`

Creates a device in the system.

### Sample request

```bash
curl -X POST 'http://127.0.0.1:8000/devices' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'Content-Type: application/json' \
  -d '{
  "name": "Desk Lamp",
  "device_type": "light",
  "location": "Office"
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
      <td>The name of the device.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>device_type</b></td>
      <td>The type of device.</td>
      <td>String</td>
      <td>Required</td>
    </tr>
    <tr>
      <td><b>location</b></td>
      <td>The location of the device.</td>
      <td>String</td>
      <td>Optional, default is <code>null</code></td>
    </tr>
  </tbody>
</table>

### Sample response

```json
{
  "id": 3,
  "name": "Desk Lamp",
  "device_type": "light",
  "location": "Office",
  "is_active": false    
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
      <td>The system-assigned ID for the device.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>name</b></td>
      <td>The name of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>device_type</b></td>
      <td>The description of the type of home device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>location</b></td>
      <td>The location of the device.</td>
      <td>String</td>
    </tr>
    <tr>
      <td><b>is_active</b></td>
      <td>Whether the device is active. Defaults to <code>false</code> after creation.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>

## Delete a device

`DELETE /devices/{device_id}`

Deletes a device from the system using a specifed ID. `{device_id}` is an integer.

Returns `204 No Content` on success with empty response body.

### Sample request

```bash
curl -X DELETE 'http://127.0.0.1:8000/devices/3' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9'
```

## Update device state

`PUT /devices/{device_id}/state`

Activates or deactivates a device. `{device_id}` is an integer.

### Sample request

```bash
curl -X PUT 'http://127.0.0.1:8000/devices/3/state' \
  -H 'Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9' \
  -H 'Content-Type: application/json' \
  -d '{
  "is_active": true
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
      <td><b>is_active</b></td>
      <td>Whether the device is active.</td>
      <td>Boolean</td>
      <td>Required</td>
    </tr>
  </tbody>
</table>

### Sample response

```json
{
  "id": 3,    
  "is_active": true    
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
      <td>The system-assigned ID for the device.</td>
      <td>Integer</td>
    </tr>
    <tr>
      <td><b>is_active</b></td>
      <td>The current active state of the device.</td>
      <td>Boolean</td>
    </tr>
  </tbody>
</table>
