.. _swift:

Swift Programming Language
==========================

.. figure:: assets/swift-language-architecture.svg
   :alt: Architectural diagram of the Swift compilation pipeline from Swift source through Swift Intermediate Language (SIL) to LLVM IR and native machine binary, alongside Automatic Reference Counting (ARC), value types, and actor concurrency.
   :align: center
   :width: 100%
   :class: topic-infographic

   Trace Swift source code through SIL optimization and LLVM compilation to deterministic native binaries.

Overview
--------

Swift is a statically typed, compiled, general-purpose programming language
designed for code safety, execution speed, and expressive syntax. Originally
created by Apple to succeed Objective-C across macOS and iOS, Swift is now
developed as an open-source project at `swift.org <https://www.swift.org/>`__
supporting macOS, Linux, Windows, and embedded microcontrollers.

Swift eliminates common programming errors through deliberate language design:

- **Type Safety and Inference:** Types are checked at compile time; explicit type
  annotations are optional when values can be inferred.
- **Null Safety through Optionals:** Variables cannot hold `nil` unless explicitly
  declared as an Optional (`Type?`).
- **Deterministic Memory Management:** Automatic Reference Counting (ARC) inserts
  retain and release operations at compile time, eliminating Stop-the-World
  garbage collection pauses.
- **Value Semantics by Default:** Structs and enums are copied by value, preventing
  unintended shared mutable state across threads.
- **Compiler-Checked Concurrency:** The Swift 6 language mode prevents data races
  at compile time using `Sendable` checking and actor isolation.

.. _swift-installation:

Installation and Toolchain Setup
--------------------------------

Swift provides official toolchains for macOS, Linux distributions (Ubuntu,
Debian, Fedora, Amazon Linux), and Windows.

On macOS
~~~~~~~~

Install the Xcode Command Line Tools via Terminal:

.. code-block:: bash

   xcode-select --install

Verify the active toolchain:

.. code-block:: bash

   swift --version

On Linux (Ubuntu / Debian / RHEL)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The recommended installation manager on Linux is `swiftly <https://swiftlang.github.io/swiftly/>`__,
which installs and manages multiple toolchain versions:

.. code-block:: bash

   curl -O https://swift-server.github.io/swiftly/swiftly-install.sh
   bash swiftly-install.sh
   source ~/.local/share/swiftly/env.sh
   swiftly install latest

Verify the installed Linux toolchain:

.. code-block:: bash

   swift --version

---

.. _swift-program-structure:

Program Structure and Package Manager
-------------------------------------

Swift programs are organized and distributed using the **Swift Package Manager
(SwiftPM)**, the official build tool integrated into the `swift` CLI.

Initialize an Executable Project
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Create a project directory and initialize an executable package:

.. code-block:: bash

   mkdir system-monitor
   cd system-monitor
   swift package init --type executable

This command creates a standardized directory structure:

.. code-block:: text

   system-monitor/
   ├── Package.swift
   └── Sources/
       └── main.swift

Examine `Package.swift`, the declarative manifest describing dependencies and
build targets:

.. code-block:: swift

   // swift-tools-version: 6.0
   import PackageDescription

   let package = Package(
       name: "system-monitor",
       platforms: [
           .macOS(.v13)
       ],
       dependencies: [],
       targets: [
           .executableTarget(
               name: "system-monitor",
               dependencies: []
           )
       ]
   )

Write the entry point inside `Sources/main.swift`:

.. code-block:: swift

   import Foundation

   let hostName = Host.current().localizedName ?? "localhost"
   let timestamp = ISO8601DateFormatter().string(from: Date())

   print("[\(timestamp)] System monitor initialized on host: \(hostName)")

Build and run the executable:

.. code-block:: bash

   swift run
   swift build -c release
   ./.build/release/system-monitor

`swift run` compiles and executes the program in debug mode.
`swift build -c release` produces an optimized Ahead-Of-Time (AOT) machine
binary inside `.build/release/`.

---

.. _swift-language-fundamentals:

Language Fundamentals
---------------------

Variables, Constants and Types
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use `let` to declare immutable constants and `var` for mutable variables.
Always prefer `let` unless mutation is required:

.. code-block:: swift

   let servicePort: Int = 8080        // Explicit type annotation
   let serviceName = "telemetry-api"  // Type inferred as String
   var activeConnections = 0          // Mutable integer

   activeConnections += 1
   print("\(serviceName) listening on port \(servicePort). Active: \(activeConnections)")

Common built-in types include `Int`, `Double`, `Float`, `Bool`, `String`,
`Array`, `Set`, and `Dictionary`.

Optionals and Safe Unwrapping
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An **Optional** represents a value that can either hold a wrapped value or `nil`
(no value). In Swift, non-optional types can never be `nil`:

.. code-block:: swift

   var serverConfig: String? = "timeout=30s"

Unwrap optionals safely using `if let` (optional binding) or `guard let`
(early exit):

.. code-block:: swift

   // Optional binding
   if let config = serverConfig {
       print("Configuration loaded: \(config)")
   } else {
       print("No configuration provided; using defaults.")
   }

   // Nil-coalescing operator provides a default value
   let timeoutSetting = serverConfig ?? "timeout=60s"

`guard let` enforces early exit inside functions when a required value is missing:

.. code-block:: swift

   func parsePort(_ input: String?) -> Int {
       guard let input, let port = Int(input), port > 0 && port <= 65535 else {
           return 8080 // Safe fallback port
       }
       return port
   }

Value Types (Structs) vs. Reference Types (Classes)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Swift emphasizes **value semantics**:

- **Structs and Enums (Value Types):** Stored inline (frequently on the stack),
  copied when assigned or passed to a function, and immune to unintended shared
  mutation.
- **Classes (Reference Types):** Stored on the heap and referenced by pointer;
  multiple variables refer to the identical shared instance.

.. code-block:: swift

   // Value type: Struct
   struct MetricSnapshot {
       var cpuPercent: Double
       var memoryMegabytes: Int
   }

   var metricA = MetricSnapshot(cpuPercent: 12.5, memoryMegabytes: 512)
   var metricB = metricA // Creates an independent copy

   metricB.cpuPercent = 88.0
   print(metricA.cpuPercent) // Still 12.5 (unaffected by metricB mutation)

Protocols and Protocol-Oriented Programming (POP)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A **protocol** defines a blueprint of methods, properties, and requirements.
Swift favors protocol composition over deep class inheritance:

.. code-block:: swift

   protocol HealthCheckable {
       var serviceIdentifier: String { get }
       func checkHealth() -> Bool
   }

   struct DatabaseService: HealthCheckable {
       let serviceIdentifier = "postgres-primary"

       func checkHealth() -> Bool {
           // Verify connectivity
           return true
       }
   }

   func reportStatus(service: any HealthCheckable) {
       let status = service.checkHealth() ? "HEALTHY" : "DEGRADED"
       print("[\(service.serviceIdentifier)] Status: \(status)")
   }

---

.. _swift-memory-management-arc:

Memory Management: Automatic Reference Counting (ARC)
------------------------------------------------------

Swift manages memory automatically using **Automatic Reference Counting (ARC)**.
Unlike runtimes that run periodic tracing garbage collectors (such as Java,
Python, or Go), Swift's compiler tracks the lifetime of reference types and
inserts `retain` and `release` calls directly into the compiled binary.

When a class instance's reference count reaches zero, its memory is deallocated
immediately.

Breaking Strong Reference Cycles
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When two class instances hold strong references to each other, a **retain cycle**
occurs, preventing memory from being freed:

.. code-block:: swift

   class WorkerNode {
       let nodeID: String
       weak var clusterManager: ClusterManager? // 'weak' prevents reference cycle

       init(nodeID: String) {
           self.nodeID = nodeID
       }

       deinit {
           print("WorkerNode \(nodeID) memory deallocated.")
       }
   }

   class ClusterManager {
       var workers: [WorkerNode] = []

       func register(worker: WorkerNode) {
           worker.clusterManager = self
           workers.append(worker)
       }
   }

- **`weak` references:** Always optional and mutate to `nil` when the referenced
  object deallocates.
- **`unowned` references:** Used when the referenced object is guaranteed to have
  the same or longer lifetime.

---

.. _swift-modern-concurrency:

Modern Structured Concurrency and Actors
----------------------------------------

Swift provides native structured concurrency using `async`/`await`, task groups,
and **actors**.

Asynchronous Functions
~~~~~~~~~~~~~~~~~~~~~~

Functions performing I/O or long-running work yield execution cooperatively:

.. code-block:: swift

   import Foundation

   struct EndpointStatus: Decodable {
       let status: String
   }

   func checkEndpoint(url: URL) async throws -> String {
       let (data, response) = try await URLSession.shared.data(from: url)

       guard let httpResponse = response as? HTTPURLResponse, httpResponse.statusCode == 200 else {
           throw URLError(.badServerResponse)
       }

       let decoded = try JSONDecoder().decode(EndpointStatus.self, from: data)
       return decoded.status
   }

Actors for Thread-Safe State Isolation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An `actor` is a reference type that protects its mutable state by ensuring that
only one task executes its code at any given time, preventing data races:

.. code-block:: swift

   actor RequestCounter {
       private var count = 0

       func recordRequest() -> Int {
           count += 1
           return count
       }

       func currentCount() -> Int {
           return count
       }
   }

Calling actor methods from the outside requires `await`, ensuring thread safety
without manual mutex locks:

.. code-block:: swift

   let counter = RequestCounter()

   Task {
       let current = await counter.recordRequest()
       print("Total recorded requests: \(current)")
   }

---

.. _swift-real-world-utility:

Production Example: Concurrent System Health Checker
----------------------------------------------------

The following executable utility queries multiple endpoints concurrently using
structured `TaskGroup` parallelism and formatted command output:

.. code-block:: swift

   import Foundation

   struct ServiceTarget: Sendable {
       let name: String
       let endpoint: URL
   }

   struct HealthResult: Sendable {
       let name: String
       let isReachable: Bool
       let responseTimeMs: Double
   }

   func probeService(_ target: ServiceTarget) async -> HealthResult {
       let start = ContinuousClock.now
       do {
           let (_, response) = try await URLSession.shared.data(from: target.endpoint)
           let elapsed = ContinuousClock.now - start
           let isOk = (response as? HTTPURLResponse)?.statusCode == 200
           let ms = Double(elapsed.components.attoseconds) / 1_000_000_000_000_000.0
           return HealthResult(name: target.name, isReachable: isOk, responseTimeMs: ms)
       } catch {
           return HealthResult(name: target.name, isReachable: false, responseTimeMs: 0.0)
       }
   }

   @main
   struct HealthCheckRunner {
       static func main() async {
           let targets = [
               ServiceTarget(name: "Auth Service", endpoint: URL(string: "https://httpbin.org/status/200")!),
               ServiceTarget(name: "Catalog API", endpoint: URL(string: "https://httpbin.org/status/200")!),
               ServiceTarget(name: "Payment Gateway", endpoint: URL(string: "https://httpbin.org/status/500")!)
           ]

           print("Initiating parallel health probes across \(targets.count) services...")

           // Structured task group executes probes concurrently
           await withTaskGroup(of: HealthResult.self) { group in
               for target in targets {
                   group.addTask {
                       await probeService(target)
                   }
               }

               for await result in group {
                   let icon = result.isReachable ? "[OK]" : "[FAIL]"
                   print(String(format: "%@ %-18s latency: %.2f ms", icon, result.name, result.responseTimeMs))
               }
           }
       }
   }

Related Topics
--------------

- :doc:`Programming Language Domains and Ecosystems <programming_language_domains>`:
  Deep-dive into Swift's application across iOS/macOS, Server-Side Vapor, Core ML,
  and Embedded Swift on microcontrollers.
- :doc:`Programming Fundamentals <index>`:
  Core language paradigms, data types, and developer vocabulary.
- :doc:`Go for DevOps Tools <go>`:
  Another statically typed, compiled systems language for operational tooling.
- :doc:`Python <python>`:
  Comprehensive reference for dynamic data manipulation and backend services.

References
----------

- `Swift.org Documentation <https://www.swift.org/documentation/>`__
- `The Swift Programming Language Book <https://docs.swift.org/swift-book/>`__
- `Swift Package Manager Documentation <https://www.swift.org/package-manager/>`__
- `Swift Evolution Proposals <https://github.com/apple/swift-evolution>`__
- `Server-Side Swift with Vapor <https://vapor.codes/>`__
- `Embedded Swift User Guide <https://github.com/apple/swift/blob/main/docs/EmbeddedSwift/EmbeddedSwiftUserGuide.md>`__

