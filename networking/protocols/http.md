# http
## Methods
| Method | Example            | Output                | Description                                                                                              |
|--------|--------------------|-----------------------|----------------------------------------------------------------------------------------------------------|
| GET    | /api/customers     | Return all customers  | Retrive data from server. It should retrive data and should have no side effect.                         |
| POST   | /api/customers     | Post data to server   | Used to send data to a server to create a new resource. The data is included in the body of the request. |
| PUT    | /api/customers/123 | Update customer by ID | Similar to **POST**, but it's used to update an existing resource.                                       |
| PATCH  | /api/customers/123 | Partial update        | Used to update resources but it only updates the fields that were included in the body.                  |
| DELETE | /api/customers/123 | Delete customer by ID | Deletes a resource. Regardless of number of calls, it returns the same result.                           |
| HEAD   | /api/customers     | Similar to to **GET**, but doesn't return the list of customers | Typically used to check if a resource is available and to get the meta data |
| OPTIONS| /api/main.html/1.1 | Return permitted HTTP methods in this URL | Used to get information about the possible communication options for the given URL or asterisk to refer to the enitire server. |
| TRACE  | /api/main.html       | Responds the exact request that client sent | Usd for diagnosis purposes. It echoes the received request so that a client can see what changes or additions have been made by intermediate servers. |
| CONNECT| `www.example.com:8080` | Connect to the URL Provided | Used for making end to end connections between a client and a server, it makes a two way connection like a tunnel betwen them. |

## Response Status Codes
1. Informational responses (100 – 199)
2. Successful responses (200 – 299)
3. Redirection messages (300 – 399)
4. Client error responses (400 – 499)
5. Server error responses (500 – 599)
