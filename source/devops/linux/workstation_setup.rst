Linux Development Workstation Setup
===================================

A useful Linux development workstation has a maintained operating system,
reliable package tools, an editor, version control, language-specific
environments, and a secure way to reach remote systems. Install only what
the projects you support need.

Install a Base Toolset
----------------------

On Debian or Ubuntu, a small command-line toolset can be installed with APT:

.. code-block:: bash

   sudo apt update
   sudo apt install --yes ca-certificates curl git jq nano vim openssh-client

Package names and package managers differ by distribution. Verify the package
source and supported release before installing third-party repositories.
Check the installed tools:

.. code-block:: bash

   git --version
   python3 --version
   ssh -V
   nano --version
   vim --version

Text Editors: Nano and Vim
--------------------------

Both editors can change configuration files over a remote terminal. Use
``sudoedit FILE`` or an editor with the least privilege needed; avoid running
a full interactive editor as root when a safer option is available.

.. list-table:: Basic Nano and Vim actions
   :header-rows: 1
   :widths: 22 39 39

   * - Task
     - Nano
     - Vim
   * - Open a file
     - Run ``nano FILE``.
     - Run ``vim FILE``.
   * - Save
     - Press ``Ctrl+O``, then ``Enter``.
     - Press ``Esc``, type ``:w``, then press ``Enter``.
   * - Exit
     - Press ``Ctrl+X``; answer the save prompt if shown.
     - Press ``Esc``, type ``:q``, then press ``Enter``.
   * - Save and exit
     - Press ``Ctrl+O``, ``Enter``, then ``Ctrl+X``.
     - Press ``Esc``, type ``:wq``, then press ``Enter``.

Vim starts in normal mode. Press ``i`` to insert text and ``Esc`` to return to
normal mode. If a configuration change may interrupt remote access, validate
the service configuration and keep a second working session open before
reloading it.

Configure Project Environments
-------------------------------

Keep project dependencies separate. For Python, use a virtual environment
and the project's dependency file; for Go, commit ``go.mod`` and
``go.sum`` when dependencies are used. Follow each project's lockfile and
version-manager conventions instead of upgrading every global toolchain.

.. code-block:: bash

   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install --upgrade pip

The commands above create a local environment. Activate it only in the
project where it belongs. See :doc:`Python <../../programming/python>` and
:doc:`Go for DevOps Tools <../../programming/go>` for language workflows.

Remote Development and Daily Maintenance
-----------------------------------------

Use SSH keys for remote access and store private keys with restrictive
permissions. Configure an SSH host alias instead of repeating connection
options; see :doc:`SSH and a LAMP Web Server <ssh_and_lamp>`. Use
:doc:`Git <../../git/index>` for source changes and inspect its configuration
before changing commit identity.

Keep the operating system and tools updated through the distribution's
package manager. Back up personal work and configuration that cannot be
recreated. Avoid copying secrets or machine-specific state into dotfiles or a
public repository.

Related Topics
--------------

* :doc:`Linux Fundamentals <index>`
* :doc:`Linux Command Reference <commands>`
* :doc:`Bash Scripting and Task Automation <bash_scripting>`
* :doc:`Git <../../git/index>`
