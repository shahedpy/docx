.. _spring-boot-rest-apis:

Building REST APIs with Spring Boot
===================================

Overview
--------

Spring Web (Spring MVC) implements RESTful HTTP APIs on top of
``DispatcherServlet``, Jackson JSON serialization, and Jakarta Bean Validation.
This page focuses on Spring Boot controller mechanics, request binding, DTO
separation, validation, and centralized exception handling. For general REST
constraints, status codes, and API versioning theory, see
:doc:`API Fundamentals <../api>` and
:doc:`REST API Design Patterns <../rest_api_design_patterns>`.

``@Controller`` vs ``@RestController``
--------------------------------------

.. list-table:: Choosing Between @Controller and @RestController
   :header-rows: 1
   :widths: 22 39 39

   * - Aspect
     - ``@Controller``
     - ``@RestController``
   * - Primary purpose
     - Traditional server-rendered web pages (MVC).
     - Machine-readable JSON/XML REST APIs.
   * - Method return value
     - Resolved as a template view name (such as Thymeleaf) unless annotated with ``@ResponseBody``.
     - Automatically serialized into the HTTP response body.
   * - Meta-annotations
     - ``@Controller`` only.
     - Equivalent to ``@Controller`` + ``@ResponseBody``.
   * - Common use case
     - Multi-page HTML forms and admin dashboards.
     - Single-page apps, mobile backends, and microservices.

HTTP Request Mapping Annotations
--------------------------------

Map controller handlers explicitly to resource paths and HTTP methods:

.. list-table:: Spring Web Route Mapping Annotations
   :header-rows: 1
   :widths: 24 18 58

   * - Annotation
     - HTTP Method
     - Intended Operation
   * - ``@RequestMapping``
     - Custom / All
     - Class-level base URL prefix (for example ``@RequestMapping("/api/v1/users")``) or custom method routes.
   * - ``@GetMapping``
     - ``GET``
     - Retrieve a resource or paginated collection safely and idempotently.
   * - ``@PostMapping``
     - ``POST``
     - Create a new resource or trigger a non-idempotent workflow.
   * - ``@PutMapping``
     - ``PUT``
     - Replace an entire target resource idempotently.
   * - ``@PatchMapping``
     - ``PATCH``
     - Apply a partial update to selected fields.
   * - ``@DeleteMapping``
     - ``DELETE``
     - Delete the identified resource.

Handling Inputs and Craft Responses
-----------------------------------

Spring binds URI path segments, query parameters, and JSON payloads directly
to Java method parameters:

- ``@PathVariable`` extracts dynamic segments from the URL path (``/users/{id}``).
- ``@RequestParam`` extracts query string parameters (``/users?name=Ada&page=0``),
  with optional ``required`` and ``defaultValue`` attributes.
- ``@RequestBody`` uses Jackson to deserialize the JSON request body into a Java
  DTO object.
- ``ResponseEntity<T>`` gives explicit control over the HTTP status code,
  response headers, and body.

.. figure:: assets/spring-boot-rest-request-pipeline.svg
   :alt: Request flow showing DispatcherServlet binding JSON to CreateUserDTO via @RequestBody and @Valid, routing valid payloads through @Service to HTTP 201 ResponseEntity, and routing invalid inputs to @RestControllerAdvice for HTTP 400 ProblemDetail JSON.
   :align: center
   :class: topic-infographic

   Spring Boot request binding, DTO validation, and centralized exception routing.

.. code-block:: java

   @RestController
   @RequestMapping("/api/v1/users")
   public class UserController {
       private final UserService userService;

       public UserController(UserService userService) {
           this.userService = userService;
       }

       @GetMapping("/{id}")
       public ResponseEntity<UserResponseDTO> getUser(@PathVariable Long id) {
           return ResponseEntity.ok(userService.findById(id));
       }

       @GetMapping
       public ResponseEntity<List<UserResponseDTO>> searchUsers(
               @RequestParam(required = false) String role,
               @RequestParam(defaultValue = "20") int limit) {
           return ResponseEntity.ok(userService.search(role, limit));
       }

       @PostMapping
       public ResponseEntity<UserResponseDTO> createUser(
               @Valid @RequestBody CreateUserDTO request) {
           UserResponseDTO created = userService.create(request);
           return ResponseEntity.status(HttpStatus.CREATED)
                   .header("X-Resource-Id", String.valueOf(created.id()))
                   .body(created);
       }
   }

Data Transfer Objects (DTOs) vs Entities
----------------------------------------

Always bind API requests and responses to dedicated **DTOs** (or Java
``record`` types) instead of exposing JPA ``@Entity`` classes directly at the
controller boundary:

- **Security:** Prevents leaking password hashes, internal flags, or audit
  columns, and blocks mass-assignment attacks where clients inject unexpected
  fields (such as ``role: "ADMIN"``) into persistence binding.
- **Contract stability:** Database columns and entity relationships can refactor
  without breaking public API JSON payloads.
- **Serialization safety:** Eliminates accidental ``LazyInitializationException``
  errors or infinite JSON recursion on bidirectional JPA associations.

Request Validation with Jakarta Bean Validation
-----------------------------------------------

Add ``@Valid`` beside ``@RequestBody`` so Spring validates incoming DTOs before
entering the service layer and rejects malformed input with HTTP ``400``:

.. list-table:: Common Bean Validation Constraints
   :header-rows: 1
   :widths: 26 74

   * - Annotation
     - Validation Rule
   * - ``@NotNull``
     - Value must not be ``null`` (permits empty strings or empty lists).
   * - ``@NotEmpty``
     - String, collection, map, or array must not be ``null`` and must have size > 0.
   * - ``@NotBlank``
     - String must not be ``null`` and must contain at least one non-whitespace character.
   * - ``@Size(min, max)``
     - Enforces string length or collection size bounds.
   * - ``@Email``
     - Validates syntactically well-formed email addresses.
   * - ``@Min`` / ``@Max``
     - Enforces inclusive lower and upper bounds on integer numeric fields.

.. code-block:: java

   import jakarta.validation.constraints.Email;
   import jakarta.validation.constraints.Min;
   import jakarta.validation.constraints.NotBlank;
   import jakarta.validation.constraints.Size;

   public record CreateUserDTO(
       @NotBlank @Size(min = 2, max = 80) String name,
       @NotBlank @Email String email,
       @Min(18) int age
   ) {}

Global Exception Handling
-------------------------

Use ``@RestControllerAdvice`` paired with ``@ExceptionHandler`` methods to keep
error formatting consistent across every controller without repeating
``try``/``catch`` blocks. Spring Boot 3+ also supports standard RFC 9457
``ProblemDetail`` payloads:

.. code-block:: java

   import org.springframework.http.HttpStatus;
   import org.springframework.http.ProblemDetail;
   import org.springframework.web.bind.MethodArgumentNotValidException;
   import org.springframework.web.bind.annotation.ExceptionHandler;
   import org.springframework.web.bind.annotation.RestControllerAdvice;

   @RestControllerAdvice
   public class GlobalExceptionHandler {

       @ExceptionHandler(MethodArgumentNotValidException.class)
       public ProblemDetail handleValidationError(MethodArgumentNotValidException ex) {
           ProblemDetail problem = ProblemDetail.forStatus(HttpStatus.BAD_REQUEST);
           problem.setTitle("Validation Failed");
           problem.setProperty("errors", ex.getBindingResult().getFieldErrors().stream()
                   .map(err -> err.getField() + ": " + err.getDefaultMessage())
                   .toList());
           return problem;
       }

       @ExceptionHandler(ResourceNotFoundException.class)
       public ProblemDetail handleNotFound(ResourceNotFoundException ex) {
           ProblemDetail problem = ProblemDetail.forStatusAndDetail(
                   HttpStatus.NOT_FOUND, ex.getMessage());
           problem.setTitle("Resource Not Found");
           return problem;
       }
   }

Related Topics
--------------

- :doc:`Spring Boot Fundamentals <index>`
- :doc:`Spring Data JPA and Hibernate <jpa_and_hibernate>`
- :doc:`REST API Design Patterns <../rest_api_design_patterns>`
- :doc:`Web Security Threats <../web_security_threats>`

