Bash Scripting and Task Automation
==================================

Bash is useful for short automation that coordinates shell commands on
Linux and other Unix-like systems. Use Python or another general-purpose
language when the workflow needs substantial data structures, portable APIs,
or complex error handling. See :doc:`Programming Languages for DevOps
<../../programming/index>` for a comparison.

Write a Safe Script
-------------------

Start with a shebang, strict handling, quoted variables, and an explicit
failure path. This example checks a systemd service without changing it:

.. code-block:: bash

   #!/usr/bin/env bash
   set -euo pipefail

   service_name="${1:-nginx}"

   if systemctl is-active --quiet "$service_name"; then
       printf 'Service %s is active.\n' "$service_name"
   else
       status=$?
       printf 'Service %s is not active.\n' "$service_name" >&2
       exit "$status"
   fi

Save it as ``check-service`` and run it:

.. code-block:: bash

   chmod +x check-service
   ./check-service
   ./check-service ssh

``set -euo pipefail`` helps expose failed commands, unset variables, and
pipeline failures. It does not replace deliberate error handling: commands
that may fail as part of normal control flow belong in an ``if`` test, as in
the example.

Arguments, Loops, and Files
---------------------------

Use ``read -r`` to preserve backslashes in input and quote expansions so a
path with spaces remains one argument:

.. code-block:: bash

   read -r -p "Environment name: " environment
   printf 'Selected environment: %s\n' "$environment"

Use arrays for a list of arguments rather than building a command string:

.. code-block:: bash

   command=(git status --short)
   "${command[@]}"

For filenames that may contain spaces or newlines, use NUL-delimited output:

.. code-block:: bash

   find ./logs -type f -name '*.log' -print0 |
       while IFS= read -r -d '' file; do
           printf 'Found: %s\n' "$file"
       done

Do not parse ``ls`` output, evaluate user input with ``eval``, or rely on
unquoted variables for file operations.

Schedule Repeated Work
----------------------

Use a systemd timer for host tasks that need service dependencies, journal
logs, or lifecycle management. Use cron for a simple scheduled command when
its environment and logging are explicitly handled. In either case:

1. Make the script safe to rerun or document why it is not idempotent.
2. Use absolute paths for executables and input files.
3. Write logs to a controlled location and rotate them.
4. Alert on failures instead of assuming a scheduled run succeeded.
5. Test against a non-production target before enabling the schedule.

Troubleshooting and Maintenance
-------------------------------

Run a syntax check before executing a changed script:

.. code-block:: bash

   bash -n ./check-service

Use ShellCheck to find common quoting and portability errors. Review every
suggested change because static analysis cannot understand all operational
assumptions. Keep environment-specific settings in arguments or protected
configuration files, not hard-coded credentials.

Related Topics
--------------

* :doc:`Linux Command Reference <commands>`
* :doc:`Linux System Administration <system_administration>`
* :doc:`Python <../../programming/python>`
* :doc:`Go for DevOps Tools <../../programming/go>`
