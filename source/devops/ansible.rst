Ansible Configuration Management
=================================

Configuration management applies a known configuration to existing systems.
Ansible uses inventories to identify managed hosts, modules to perform
operations, and YAML playbooks to group those operations into repeatable
plays. It usually connects to Linux hosts over SSH and does not require a
resident Ansible agent on each host.

Use Ansible for operating-system packages, files, users, services, application
configuration, and supported network-device tasks. Use an IaC tool such as
Terraform to provision cloud infrastructure when its resource lifecycle and
state model fit the task. The tools can be used together when ownership
boundaries are clear.

Prepare a Control Node and Inventory
------------------------------------

Install a currently supported Ansible release on a control node using the
official installation guide. Ensure that the control node has network access
to the managed hosts, a supported SSH method, and a suitable Python
interpreter on hosts for the modules in use.

Create an inventory file named ``inventory.ini``:

.. code-block:: ini

   [web]
   web-01.example.net ansible_user=automation
   web-02.example.net ansible_user=automation

   [database]
   db-01.example.net ansible_user=automation

Group variables can describe shared configuration. Keep credentials in
Ansible Vault or an external secret manager rather than in a plaintext
inventory committed to Git.

Inspect and test the inventory:

.. code-block:: bash

   ansible-inventory -i inventory.ini --graph
   ansible web -i inventory.ini --module-name ansible.builtin.ping

Ansible's ``ping`` module tests Ansible connectivity and Python execution; it
is not the same as an ICMP network ping.

Write a Playbook
----------------

This playbook ensures Nginx is installed and running on the web group. The
package name and service name may vary by operating system:

.. code-block:: yaml

   ---
   - name: Configure web servers
     hosts: web
     become: true
     tasks:
       - name: Install Nginx
         ansible.builtin.package:
           name: nginx
           state: present

       - name: Ensure Nginx is enabled and running
         ansible.builtin.service:
           name: nginx
           state: started
           enabled: true

Run the playbook against the intended inventory and limit the first run to a
lab host:

.. code-block:: bash

   ansible-playbook -i inventory.ini site.yml --limit web-01.example.net --check --diff
   ansible-playbook -i inventory.ini site.yml --limit web-01.example.net
   ansible-playbook -i inventory.ini site.yml

Check mode is a preview, not a complete simulation: support differs by
module, and templates or commands may report incomplete results. Review the
diff and host list before applying a production change.

Playbook Techniques
-------------------

Use variables for values that differ across environments, handlers for
services that should reload only after a change, and templates for structured
configuration. Use loops for a list of similar resources and conditionals
only when the host facts or task state justify different behavior.

.. code-block:: yaml

   - name: Configure web servers
     hosts: web
     become: true
     vars:
       listen_port: 8080
     tasks:
       - name: Install Nginx
         ansible.builtin.package:
           name: nginx
           state: present

       - name: Install the application virtual host
         ansible.builtin.template:
           src: templates/web.conf.j2
           dest: /etc/nginx/conf.d/web.conf
           owner: root
           group: root
           mode: "0644"
         register: web_template

       - name: Validate the Nginx configuration after a template change
         ansible.builtin.command: nginx -t
         changed_when: false
         when: web_template is changed

       - name: Reload Nginx after a template change
         ansible.builtin.service:
           name: nginx
           state: reloaded
         when: web_template is changed

Tag tasks to select a meaningful subset, but keep the default playbook run
safe and complete. Avoid using ``shell`` when a built-in module can express
the desired state. If a command is unavoidable, define when it changes state
and make retries safe.

Roles and Load Balancer Configuration
-------------------------------------

Roles package tasks, handlers, templates, files, defaults, and metadata into
a reusable directory. A small web configuration role might use:

.. code-block:: text

   roles/
     nginx_proxy/
       defaults/main.yml
       handlers/main.yml
       tasks/main.yml
       templates/web.conf.j2

Separate the target host group from the application backend group. A Jinja2
template can render backend host addresses from inventory:

.. code-block:: text

   upstream application {
   {% for host in groups['app'] %}
       server {{ hostvars[host]['ansible_host'] | default(host) }}:8000;
   {% endfor %}
   }

   server {
       listen {{ listen_port }};
       location / {
           proxy_pass http://application;
       }
   }

This example creates a basic upstream list. A production load balancer also
needs a deliberate TLS and certificate strategy, health checks, timeouts,
logging, security headers where appropriate, and a failure policy tested
against the application.

Variables, Tags, and Database Configuration
--------------------------------------------

Keep common values in role defaults, environment-specific values in
``group_vars`` or ``host_vars``, and secrets in Vault or a secret manager.
Prefer descriptive variable names such as ``application_database_name`` and
validate required values before deploying a service.

For database configuration, use a role or supported database collection that
matches the database and operating system. Separate database packages,
configuration, users, schema migration, and backup ownership. Do not place a
production database password in a playbook, command-line variable, or
unencrypted inventory. Use database-specific least-privilege accounts and
verify connectivity and backups after a change.

Use tags for independently safe tasks such as a read-only status check or a
bounded configuration update. Document tag dependencies: selecting one task
can skip the handler or prerequisite that makes it safe.

Protect Secrets with Ansible Vault
----------------------------------

Create and edit an encrypted variables file:

.. code-block:: bash

   mkdir -p group_vars/database
   ansible-vault create group_vars/database/vault.yml
   ansible-vault edit group_vars/database/vault.yml

Store values such as ``vault_database_password`` in the encrypted file and
reference them from normal variables. Prompt for the vault password when
running a playbook:

.. code-block:: bash

   ansible-playbook -i inventory.ini site.yml --ask-vault-pass

Keep password files out of Git and protect their permissions if the team's
workflow uses them. Anyone with the vault password and encrypted file can
decrypt its contents. Rotate secrets through the owning secret system and
avoid printing them with debug tasks.

AWX and Ansible Automation Controller
--------------------------------------

AWX is the upstream community project for a web interface and automation
services around Ansible. Red Hat Ansible Automation Platform provides a
supported enterprise platform that includes Automation Controller and
related components. Evaluate support, upgrade, execution environment,
credential, audit, and access-control requirements before choosing one.

These platforms can schedule jobs, store approved credentials, connect
projects to source control, and present job results. They do not make an
unsafe playbook safe: use code review, inventory limits, approval rules,
least privilege, and tested rollback procedures.

Verification and Troubleshooting
---------------------------------

.. code-block:: bash

   ansible --version
   ansible-inventory -i inventory.ini --list
   ansible web -i inventory.ini --module-name ansible.builtin.ping
   ansible-playbook -i inventory.ini site.yml --syntax-check

For an unreachable host, verify DNS, routing, SSH host keys, account access,
``sudo`` rights, and the selected Python interpreter. For unexpected changes,
inspect facts, variables, task output, templates, and the order in which the
playbook applies tasks and handlers.

Related Topics
--------------

* :doc:`Linux System Administration <linux/system_administration>`
* :doc:`Bash Scripting <linux/bash_scripting>`
* :doc:`Infrastructure as Code with Terraform <terraform>`
* :doc:`Network Automation <../networking/network_automation>`
* :doc:`CI/CD <delivery/cicd>`

References
----------

* `Ansible getting started <https://docs.ansible.com/projects/ansible/latest/getting_started/>`__
* `Ansible playbooks <https://docs.ansible.com/ansible/latest/playbook_guide/playbooks_intro.html>`__
* `Ansible inventory <https://docs.ansible.com/ansible/latest/inventory_guide/intro_inventory.html>`__
* `Ansible Vault <https://docs.ansible.com/ansible/latest/vault_guide/index.html>`__
* `Red Hat Ansible Automation Platform documentation <https://docs.redhat.com/en/documentation/red_hat_ansible_automation_platform/>`__
