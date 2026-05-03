TCP/IP: How Data Actually Travels
=================================

After DNS resolution, communication happens over TCP/IP.

Roles
-----

- **IP (Internet Protocol)** handles addressing and routing packets across networks.
- **TCP (Transmission Control Protocol)** provides reliable, ordered byte delivery between endpoints.

TCP behavior
------------

- Splits data into segments.
- Numbers segments for ordering.
- Uses acknowledgments and retransmission for loss recovery.
- Applies flow and congestion control.

Practical note
--------------

A single page load can involve many packets following different physical paths,
then being reassembled correctly at the destination.

Example sequence
----------------

.. code-block:: text

   Packet 1: delivered
   Packet 2: delivered
   Packet 3: lost -> retransmit
   Reassembled stream: complete
