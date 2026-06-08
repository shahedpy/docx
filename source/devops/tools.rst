============
DevOps Tools
============

TMUX
----

To install TMUX, you can use the following command:

.. code::bash

    sudo dnf install tmux

Once installed, you can start a new TMUX session by running:

.. code::bash

    tmux

Or you can create a named session:

.. code::bash

    tmux new -s my_session

To detach from the session, press ``Ctrl + b`` followed by ``d``. To reattach to the session, use:

.. code::bash

    tmux attach -t my_session

To list all TMUX sessions, use:

.. code::bash

    tmux ls

To kill a TMUX session, use:

.. code::bash

    tmux kill-session -t my_session