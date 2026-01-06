# HTTP Status Codes and Error Handling

A list of common HTTP status codes and tips for error handling.

## HTTP Status Codes

<table>
  <thead>
    <tr>
      <th>Code</th>
      <th>Text</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><b>200</b></td>
      <td>OK</td>
      <td>Default success response.</td>
    </tr>
    <tr>
      <td><b>201</b></td>
      <td>Created</td>
      <td>New resource successfully created.</td>
    </tr>
    <tr>
      <td><b>204</b></td>
      <td>No Content</td>
      <td>Response for successful resource deletion.</td>
    </tr>
    <tr>
      <td><b>401</b></td>
      <td>Unauthorized</td>
      <td>Missing or invalid authentication. Check header and Bearer token.</td>
    </tr>
    <tr>
      <td><b>404</b></td>
      <td>Not Found</td>
      <td>Wrong endpoint path. (Note: this mock API does not check for non-existent resources.)</td>
    </tr>
    <tr>
      <td><b>405</b></td>
      <td>Method Not Allowed</td>
      <td>Invalid endpoint method (GET, POST, etc.). Check endpoint documentation.</td>
    </tr>
    <tr>
      <td><b>415</b></td>
      <td>Unsupported Media Type</td>
      <td>Incorrect Content-Type (such as XML, this API expects application/json), or missing Content-Type header.</td>
    </tr>
    <tr>
      <td><b>422</b></td>
      <td>Unprocessable Entity</td>
      <td>Request body does not match schema, or incorrect data type for path parameter. Check request body syntax or endpoint documentation.</td>
    </tr>
    <tr>
      <td><b>500</b></td>
      <td>Internal Server Error</td>
      <td>Unexpected condition encountered. Please try again later.</td>
    </tr>
    <tr>
      <td><b>503</b></td>
      <td>Service Unavailable</td>
      <td>Service can't handle requests currently. Please try again later.</td>
    </tr>
  </tbody>
</table>
