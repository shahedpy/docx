MikroTik RouterOS Basics
========================

.. _mikrotik-routeros-basics:

RouterOS is the operating system used by MikroTik routers and other network
devices. This page collects a safe starting point for connecting to a device,
reviewing its configuration, and configuring a small routed network.

The exact default configuration depends on the device model. Keep the factory
firewall and DHCP configuration until you understand what it provides.

Prerequisites
-------------

Before making changes, collect the following information:

* The device model and RouterOS version
* The ISP connection type: DHCP, static IP, or PPPoE
* The LAN subnet and desired gateway address
* A local Ethernet connection for recovery
* A tested backup or text export of the current configuration

Access the Router
-----------------

MikroTik devices can be managed with WinBox, WebFig, the mobile application,
SSH, or a local serial console. Connect a computer to a LAN port and use the
device's documented address or WinBox neighbor discovery. Do not assume that
every model uses the same port layout or default address.

Change the administrator password before exposing the management interface to
an untrusted network. Prefer management through a trusted LAN or VPN.

Create a Local Administrator
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the RouterOS terminal, replace ``username`` with the desired account name
and ``YOUR_STRONG_PASSWORD`` with a strong, unique password. The ``full``
group grants full administrative access.

.. code-block:: text

   /user add name=username group=full password="YOUR_STRONG_PASSWORD"
   /user print

Confirm that the new account appears in the list with group ``full``.

Console History and Screen
~~~~~~~~~~~~~~~~~~~~~~~~~~

From an interactive RouterOS console, clear the command history with:

.. code-block:: bash

   /console clear-history

Clear the visible console screen with ``Ctrl + L``.

Configuration Backups
---------------------

Create both a binary backup and a human-readable export before a significant
change. Store the files somewhere other than the router after downloading them.

.. code-block:: bash

   /system backup save name=before-change
   /export file=before-change

The binary backup is convenient for restoring the same or a closely related
device. The export is easier to review and adapt, but it may not contain every
device-specific or sensitive runtime detail. Protect both files because they
can contain configuration secrets.

Basic Routed Setup
------------------

The following example assumes ``ether1`` is the WAN interface and ``bridge1``
is the LAN interface. Replace the example addresses with the values for the
network being configured.

Assign a LAN address:

.. code-block:: bash

   /ip address add address=192.168.88.1/24 interface=bridge1 comment="LAN gateway"

For an ISP that assigns an address dynamically, enable a DHCP client on the
WAN interface:

.. code-block:: bash

   /ip dhcp-client add interface=ether1 disabled=no add-default-route=yes use-peer-dns=yes

For a static ISP connection, use the address, gateway, and DNS servers supplied
by the ISP instead:

.. code-block:: bash

   /ip address add address=YOUR_PUBLIC_IP/CIDR interface=ether1
   /ip route add gateway=YOUR_ISP_GATEWAY
   /ip dns set servers=YOUR_PRIMARY_DNS,YOUR_SECONDARY_DNS

If the LAN does not already have DHCP configured, use the RouterOS DHCP setup
wizard after confirming the LAN interface and subnet:

.. code-block:: bash

   /ip dhcp-server setup

Follow the prompts and select ``bridge1``. Do not create a second DHCP server
on a network that already has one.

Source NAT is normally required when private LAN addresses share a public WAN
address. Add a masquerade rule only if an equivalent rule is not already
present in the device's default configuration:

.. code-block:: bash

   /ip firewall nat add chain=srcnat out-interface=ether1 action=masquerade comment="LAN to WAN"

Verification
------------

Review interfaces, addresses, routes, leases, and firewall rules:

.. code-block:: bash

   /interface print
   /ip address print
   /ip route print
   /ip dhcp-client print
   /ip dhcp-server lease print
   /ip firewall filter print

Inspect the configured NAT rules separately:

.. code-block:: bash

   /ip firewall nat print

Test connectivity from the router, then from a LAN client:

.. code-block:: bash

   /ping 1.1.1.1 count=4
   /ping example.com count=4

The first test checks IP connectivity. The second also checks DNS resolution.
From a LAN client, confirm that it received the intended gateway and DNS
settings, then test an external address and a hostname.

Security Checklist
------------------

* Set a strong, unique password and create named users instead of sharing the
  default administrator account.
* Keep the default firewall rules unless you have reviewed their replacement.
* Restrict WinBox, WebFig, SSH, and other management services to trusted
  address lists or interfaces.
* Disable services that are not required and avoid exposing router management
  directly to the internet.
* Back up the configuration before firewall, routing, VPN, or VLAN changes.
* Update RouterOS using the release and compatibility guidance for the device.
* Test changes from a local recovery path so a remote lockout can be repaired.

.. warning::

   A firewall rule, interface change, or reset can disconnect the router or
   expose internal services. Verify each rule and keep local access available
   before applying changes remotely.

Troubleshooting
---------------

No WAN address
   Check the cable and link state, confirm the ISP connection type, and inspect
   ``/ip dhcp-client print detail``. For PPPoE, the WAN interface is the PPPoE
   client rather than the physical Ethernet interface.

LAN clients have no address
   Confirm that the DHCP server is bound to the LAN bridge, that the bridge
   contains the intended ports, and that no second DHCP server is active.

The router can ping an IP but clients cannot browse
   Check DNS settings on the clients and router, then verify that a source NAT
   rule uses the actual WAN interface. If the WAN address is dynamic, inspect
   the interface name reported by the DHCP client.

Management access was lost
   Reconnect through the LAN, WinBox MAC access where supported, or the serial
   console. Restore the last known-good configuration only after confirming the
   backup belongs to the device.

Related Topics
--------------

* `MikroTik First Time Configuration <https://help.mikrotik.com/docs/spaces/ROS/pages/328151/First%2BTime%2BConfiguration>`__
* `MikroTik Firewall Filter documentation <https://help.mikrotik.com/docs/spaces/ROS/pages/48660574/Filter>`__
* `MikroTik Configuration Management documentation <https://help.mikrotik.com/docs/spaces/ROS/pages/328155/Configuration%2BManagement>`__
