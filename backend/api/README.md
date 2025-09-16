# API

## What is API?

`API` stands for `Application Programming Interface`. It is a set of rules and protocoles that allows one piece of software to interact with another. APIs define the methods and data formats that applications can use to communicate with each other. This enables different systems to exchange information and functionalities seamlessly.

## How APIs Work?

APIs function as a communication layer between clients (such as web browsers, mobile apps, or other applications) and servers. Here’s how it typically works:

1. **Client Request:** The client sends an HTTP/HTTPS request to an API endpoint, usually via a URL.
2. **Server Processing:** The server processes the request, performing actions like fetching data, updating records, or performing calculations.
3. **Response:** The server sends back a structured response, often in JSON or XML format, containing the requested data or status of the operation.
APIs follow specific protocols, such as REST, SOAP, or GraphQL, to define how data should be exchanged.


## Types of APIs

- REST (Representational)
- gRPC
- SOAP
- Websocket APIs
- GraphQL
- OpenAPI(swagger)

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

### JWT (JSON web token)

- A JWT (or JSON Web Token) is an open standard used to share security information between two parties: a client and a server.
- Each JWT contains encoded JSON objects, including set of claims.


## API Design Principles
- Statelessness
- Caching
- Versioning
- Idempotency
- Pagination
- Error Handling
- Resource Baed URI

# API Security
- SSL/TSL Encryption
- Input Validation
- Rate Limiting
- Trottling
- Access Control (Roles & Permission)
- API Whitelistening
- CSRF (Cross-Site Request Forgery) Protection

## API Testing
- Unit Testing
- Security Testing
- Integration Testing
- Contract Testing
- Performance Testing
- Mocking & Stubmling
- Load Testing

## API Documentation
- Open API (Swagger)
- API Blueprint
- RAML
- Postman Collections
- Async API
- Readme.io
- Stoplight

## API Versioning
- URI Versioning
- Header
- Query Parameter
- Content Negotiation
- Backward Compability
- Deprecation Strategy
- Semantic Version (Major/Minor/Patch)

## Tools & Frameworks
- Postman
- Apigee
- Swagger (openAPI)
- AWS API Gateway
- Insomnia
- Express.js
- RAML (Restful API Modeling Language)

## Best Practice for better naming
1. Do not use verbs
  - GET ~~/getAllCars~~ /cars
  - POST ~~/createNewCar~~ /cars
  - DELETE ~~/deleteAllRedCars~~ /cars
2. Use plural nouns
  - car**s** instead of /car
  - user**s** instead of /user
3. Use sub-resources for relations
  - GET /cars/711/drivers/ # returns a list of drivers for car 711
  - GET /cars/711/drivers/4 # returns driver#4 for car 711
4. Filtering
  - GET /cars?color=red Returns a list of red cars
5. Sorting
  - Allow ascending and descending sorting over multiple fields.  
    GET /cars?sort=-manufacturer,+model
6. Version you API
  - /blog/api/v1
