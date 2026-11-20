Linux
=====

.. figure:: assets/linux-topic-map.svg
   :alt: A local host shows users and permissions, filesystem paths, and running services. An SSH
         channel connects it to another host for rsync synchronization. The workflow depends on key
         authentication, readable source files, and writable destination paths.
   :align: center
   :width: 100%
   :class: topic-infographic

   Remote Linux workflows build on local identity, paths, and service state.

Linux administration builds on the command reference below. Learn how users,
filesystems, processes, services, storage, and network access fit together;
then use the focused automation and server setup guides for repeatable work.
For concepts and diagnostic workflows, follow
:doc:`Linux Administration and DevOps Fundamentals <administration_fundamentals>`.

Linux and Distributions
-----------------------

Linux is the open-source kernel at the core of these systems. The kernel
manages processes, memory, devices, filesystems, and the interface between
software and hardware. A **Linux distribution** packages the kernel with
user-space programs, libraries, services, configuration, and a package manager
to provide an installable operating system.

Linux systems are commonly used for servers, workstations, embedded devices,
and network infrastructure.

Ubuntu, Debian, Fedora, Red Hat Enterprise Linux (RHEL), and Rocky Linux are
examples of distributions. They differ in areas such as package tools, default
configuration, release cadence, and support lifecycle. Check which system you
are using with ``cat /etc/os-release``; the
:doc:`command reference <commands>` includes this and other everyday commands.

Terminal, Shell, and Kernel
---------------------------

These terms describe different parts of a command-line session:

* A **terminal** is the text interface where you enter commands and see their
  output. A terminal emulator provides this interface in a graphical desktop.
* A **shell** is a command interpreter, such as Bash or Zsh. It reads commands,
  handles shell syntax, and starts programs.
* The **kernel** manages system resources and provides services programs use
  to work with processes, memory, devices, and filesystems.

In a typical session, the terminal passes your input to the shell; the shell
interprets the command and starts a program; the program requests needed system
services from the kernel. The terminal is not the shell, and the shell is not
the kernel.

For related automation, see :doc:`Bash Scripting and Task Automation
<bash_scripting>`. For more on Bash as a command interpreter, see the
`GNU Bash Reference Manual <https://www.gnu.org/software/bash/manual/html_node/What-is-Bash_003f.html>`__.

.. toctree::
   :maxdepth: 2
   :caption: Linux Topics

   Command Reference <commands>
   Administration and DevOps Fundamentals <administration_fundamentals>
   system_administration
   bash_scripting
   workstation_setup
   ssh_and_lamp
   rsync
