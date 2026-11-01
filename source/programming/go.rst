Go for DevOps Tools
===================

Go is a statically typed, compiled language used for command-line tools,
network services, and infrastructure utilities. Its standard library includes
packages for HTTP, files, processes, and structured data, so a small program
can often be built without third-party dependencies.

This guide uses Go modules, the standard way to describe a project's module
and dependencies. Install a currently supported Go release using the
`official installation instructions <https://go.dev/doc/install>`__, then
check the installation:

.. code-block:: bash

   go version

Program Structure and Hello World
---------------------------------

Create a project directory and initialize a module. Replace the module path
with the repository path you will use if the project is published:

.. code-block:: bash

   mkdir hello-go
   cd hello-go
   go mod init example.com/hello-go

Save this as ``main.go``:

.. code-block:: go

   package main

   import "fmt"

   func main() {
       fmt.Println("hello, DevOps")
   }

``package main`` marks an executable program. ``import`` makes a package
available, and ``func main`` is the entry point for the executable. Go source
files in one directory belong to a package and must declare the same package
name.

Run or compile the program:

.. code-block:: bash

   go run .
   mkdir -p bin
   go build -o bin/hello .
   ./bin/hello

``go run`` compiles and runs the package for development. ``go build`` writes
an executable for the current operating system and architecture. Build in a
clean CI job when a binary must be reproducible; set ``GOOS`` and ``GOARCH``
only when cross-compiling for a known target.

Variables, Constants, and Types
-------------------------------

Go requires declarations to have a type, either written explicitly or
inferred from the initial value:

.. code-block:: go

   package main

   import "fmt"

   func main() {
       serviceName := "catalog-api" // short declaration inside a function
       var port int = 8080
       const defaultTimeoutSeconds = 5

       fmt.Printf("%s listens on %d; timeout is %d seconds\n",
           serviceName, port, defaultTimeoutSeconds)
   }

Common built-in types include ``bool``, ``string``, signed and unsigned
integers, floating-point numbers, arrays, slices, maps, structs, and
interfaces. A declaration without an explicit initial value receives the
type's zero value: for example, ``0`` for a number, ``false`` for a boolean,
and ``""`` for a string. Convert between numeric types explicitly; Go does
not silently convert an ``int`` to a ``float64``.

Read Input and Use Pointers
---------------------------

Use a scanner when input is line-oriented. Check parsing errors instead of
assuming that user input is valid:

.. code-block:: go

   package main

   import (
       "bufio"
       "fmt"
       "os"
       "strconv"
       "strings"
   )

   func main() {
       reader := bufio.NewReader(os.Stdin)
       fmt.Print("Replica count: ")
       line, err := reader.ReadString('\n')
       if err != nil && len(line) == 0 {
           fmt.Fprintln(os.Stderr, "could not read input:", err)
           os.Exit(1)
       }

       count, err := strconv.Atoi(strings.TrimSpace(line))
       if err != nil || count < 1 {
           fmt.Fprintln(os.Stderr, "enter a positive whole number")
           os.Exit(1)
       }
       fmt.Printf("Requested replicas: %d\n", count)
   }

A pointer stores the address of a value. Pass a pointer when a function must
update the caller's value; use the zero value when no change is needed:

.. code-block:: go

   package main

   import "fmt"

   func increment(value *int) {
       *value = *value + 1
   }

   func main() {
       retries := 2
       increment(&retries)
       fmt.Println(retries) // 3
   }

The ``&`` operator takes an address and ``*`` dereferences a pointer. A nil
pointer has no value to update, so check it when a pointer may be nil. Slices
and maps already refer to shared underlying data; passing their values does
not require an extra pointer in ordinary cases.

Build a Small Application
-------------------------

Create ``main.go`` for a small, predictable command-line greeting tool:

.. code-block:: go

   package main

   import (
       "flag"
       "fmt"
       "os"
   )

   func main() {
       name := flag.String("name", "operator", "name to greet")
       flag.Parse()
       if *name == "" {
           fmt.Fprintln(os.Stderr, "name must not be empty")
           os.Exit(2)
       }
       fmt.Printf("hello, %s\n", *name)
   }

Format, test, and build the package:

.. code-block:: bash

   gofmt -w main.go
   go test ./...
   go run . --name platform-team
   go build -o bin/greet .

Commit ``go.mod`` and ``go.sum`` when the module uses dependencies. Avoid
committing generated binaries unless the repository intentionally distributes
them. In CI, run tests and build for the target platforms; do not put cloud
credentials in source code or in a compiled binary.

Related Topics
--------------

* :doc:`Programming Fundamentals <index>`
* :doc:`Python <python>`
* :doc:`Swift <swift>`
* :doc:`Programming Language Domains and Ecosystems <programming_language_domains>`
* :doc:`Bash Scripting and Task Automation <../devops/linux/bash_scripting>`
* :doc:`Networking Automation <../networking/network_automation>`

References
----------

* `A Tour of Go <https://go.dev/tour/>`__
* `How to Write Go Code <https://go.dev/doc/code>`__
* `Go command documentation <https://pkg.go.dev/cmd/go>`__
