# API

## What is API?

`API` stands for `Application Programming Interface`. It is a set of rules and protocols that allows one piece of software to interact with another. APIs define the methods and data formats that applications can use to communicate with each other. This enables different systems to exchange information and functionalities seamlessly.

## How APIs Work?

APIs function as a communication layer between clients (such as web browsers, mobile apps, or other applications) and servers. Here’s how it typically works:

1. **Client Request:** The client sends an HTTP/HTTPS request to an API endpoint, usually via a URL.
2. **Server Processing:** The server processes the request, performing actions like fetching data, updating records, or performing calculations.
3. **Response:** The server sends back a structured response, often in JSON or XML format, containing the requested data or status of the operation.
APIs follow specific protocols, such as REST, SOAP, or GraphQL, to define how data should be exchanged.


## Types of APIs

- REST (Representational State Transfer)
- gRPC
- SOAP
- WebSocket APIs
- GraphQL
- OpenAPI (Swagger)

## API Methods

- GET
- POST
- PUT
- PATCH
- DELETE
- HEAD
- OPTIONS
- CONNECT
- TRACE


## Authentication

- API Keys
- Basic Authentication
- Bearer Token
- OAuth 2.0
- OpenID Connect
- HMAC (Hashed-Based Message Authentication Code)

### JWT (JSON Web Token)

- A JWT (or JSON Web Token) is an open standard used to share security information between two parties: a client and a server.
- Each JWT contains encoded JSON objects, including a set of claims.


## API Design Principles
- Statelessness
- Caching
- Versioning
- Idempotency
- Pagination
- Error Handling
- Resource-Based URI

# API Security
- SSL/TLS Encryption
- Input Validation
- Rate Limiting
- Throttling
- Access Control (Roles & Permissions)
- API Whitelisting
- CSRF (Cross-Site Request Forgery) Protection

## API Testing
- Unit Testing
- Security Testing
- Integration Testing
- Contract Testing
- Performance Testing
- Mocking & Stubbing
- Load Testing

## API Documentation
- OpenAPI (Swagger)
- API Blueprint
- RAML
- Postman Collections
- AsyncAPI
- Readme.io
- Stoplight

## API Versioning
- URI Versioning
- Header Versioning
- Query Parameter
- Content Negotiation
- Backward Compatibility
- Deprecation Strategy
- Semantic Versioning (Major/Minor/Patch)

## Tools & Frameworks
- Postman
- Apigee
- Swagger (OpenAPI)
- AWS API Gateway
- Insomnia
- Express.js
- RAML (RESTful API Modeling Language)

## Best Practices for Better Naming
1. Do not use verbs
   - GET ~~/getAllCars~~ /cars
   - POST ~~/createNewCar~~ /cars
   - DELETE ~~/deleteAllRedCars~~ /cars
2. Use plural nouns
   - car**s** instead of /car
   - user**s** instead of /user
3. Use sub-resources for relations
   - GET /cars/711/drivers/ # returns a list of drivers for car 711
   - GET /cars/711/drivers/4 # returns driver #4 for car 711
4. Filtering
   - GET /cars?color=red Returns a list of red cars
5. Sorting
   - Allow ascending and descending sorting over multiple fields.  
     GET /cars?sort=-manufacturer,+model
6. Version your API
   - /blog/api/v1
