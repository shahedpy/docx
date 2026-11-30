PostgreSQL Operations
=====================

Overview
--------

This page is the canonical reference for routine PostgreSQL connection, role,
database, permission, backup, and restore tasks.

Replace uppercase example values such as ``DB_NAME`` and ``DB_USER`` before
running a command. Use a role with only the privileges required for the task.

Connect to PostgreSQL
---------------------

Open ``psql`` as the local ``postgres`` operating-system user:

.. code-block:: bash

   sudo -u postgres psql

Connect over TCP with an explicit role, database, and host:

.. code-block:: bash

   psql -U DB_USER -d DB_NAME -h DB_HOST

Inside ``psql``, inspect the current connection or exit:

.. code-block:: psql

   \conninfo
   \q

Manage Roles
------------

List roles:

.. code-block:: psql

   \du

Create an application login role:

.. code-block:: sql

   CREATE ROLE app_user
   WITH LOGIN;

Use a dedicated runtime role with only the privileges the application needs;
keep migration and administrative permissions in separate roles. Set the
password interactively with ``\password app_user`` in ``psql`` so it is not
written into a SQL file or shell command. For remote connections, require TLS
and verify the server certificate according to the application's connection
configuration.

.. _change-postgres-password-1:

Change a Role Password
~~~~~~~~~~~~~~~~~~~~~~

Use ``\password`` to avoid placing the new password in shell history or a SQL
script:

.. code-block:: psql

   \password app_user

Manage Databases
----------------

.. _create-database-1:

Create a Database
~~~~~~~~~~~~~~~~~

Create a database owned by the application role:

.. code-block:: sql

   CREATE DATABASE app_database OWNER app_user;

The equivalent command-line workflow is:

.. code-block:: bash

   createdb --owner=app_user app_database

List and select databases:

.. code-block:: psql

   \l
   \c app_database

Delete a Database
~~~~~~~~~~~~~~~~~

.. warning::

   Deleting a database permanently removes its objects and data. Confirm the
   target name and verify that a usable backup exists before continuing.

Use the interactive option to require confirmation:

.. code-block:: bash

   dropdb --interactive DB_NAME

Verify that the database is no longer listed:

.. code-block:: psql

   \l

Manage Permissions
------------------

Grant the application role access to a database and its ``public`` schema:

.. code-block:: sql

   GRANT CONNECT ON DATABASE app_database TO app_user;
   GRANT USAGE ON SCHEMA public TO app_user;
   GRANT SELECT, INSERT, UPDATE, DELETE
   ON ALL TABLES IN SCHEMA public
   TO app_user;
   GRANT USAGE, SELECT, UPDATE
   ON ALL SEQUENCES IN SCHEMA public
   TO app_user;

Inspect database and object privileges:

.. code-block:: psql

   \l
   \dp

Back Up and Restore
-------------------

.. figure:: assets/postgresql-operations-topic-map.svg
   :alt: An administrator connects under a database role with limited privileges. PostgreSQL holds
         the working database. A backup exports recoverable data to an archive; a restore imports it
         into a separate test database. Verification checks rows, permissions, and usability rather
         than merely backup-file existence.
   :align: center
   :width: 100%
   :class: topic-infographic

   A backup becomes trustworthy when a restore test succeeds.

Create a plain-text SQL dump:

.. code-block:: bash

   pg_dump -d DB_NAME -f DB_NAME.sql

Create an empty restore target from ``template0``:

.. code-block:: bash

   createdb -T template0 RESTORED_DB_NAME

Restore the dump and stop on the first SQL error:

.. code-block:: bash

   psql -X --set ON_ERROR_STOP=on -d RESTORED_DB_NAME -f DB_NAME.sql

Verification
------------

Connect to the restored database and list its tables:

.. code-block:: bash

   psql -d RESTORED_DB_NAME

.. code-block:: psql

   \conninfo
   \dt

.. _postgresql-automated-backups-s3:

Automated PostgreSQL Backups to Amazon S3
-----------------------------------------

For automated backups, the custom archive format is usually more useful than
plain SQL: it is compressed by default and can be inspected or selectively
restored with ``pg_restore``. A successful ``pg_dump`` and a readable archive
are necessary checks, but only a restore test demonstrates that the backup is
usable. Use a ``pg_dump`` client that is compatible with the server version.

Keep one canonical backup copy in this page's workflow and use a unique object
key for each run. The example below runs as a dedicated ``pgbackup`` account,
writes logs to the systemd journal, and deletes the local archive only after
the S3 upload and a remote size check succeed. If the dump, validation,
upload, or remote check fails, the failure exit code is preserved and any
completed local archive is retained.

Configuration and credentials
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Create a private backup directory owned by the service account, for example
``/var/backups/postgresql`` with mode ``0700``. Store non-secret settings in a
root-managed systemd environment file such as ``/etc/pg-backup/backup.env``:

.. code-block:: text

   DB_HOST=db.example.invalid
   DB_PORT=5432
   DB_NAME=appdb
   DB_USER=backup_reader
   BACKUP_DIRECTORY=/var/backups/postgresql
   S3_BUCKET=example-database-backups
   S3_PREFIX=postgres
   PGPASSFILE=/var/lib/pgbackup/.pgpass
   ALERT_EMAIL=ops@example.invalid

Store the PostgreSQL password in the service account's password file, not in
the script or environment file. Set its owner to ``pgbackup`` and its mode to
``0600``; libpq ignores a Unix password file that is accessible by group or
other users. A password-file entry has this form; escape any colon or
backslash in a field with a backslash:

.. code-block:: text

   DB_HOST:DB_PORT:DB_NAME:DB_USER:DB_PASSWORD

Use an instance or workload IAM role for the AWS CLI where available, scoped
to the backup prefix. Do not put long-lived AWS access keys in the script or
scheduler configuration. Keep restore and delete permissions separate from
the upload identity where practical.

Backup script
~~~~~~~~~~~~~

Install the following as ``/usr/local/sbin/pg-backup-s3.sh`` and make it
executable. Set ``BACKUP_DIRECTORY`` to a private local filesystem that
supports ``flock``. The ``pg_dump`` and AWS CLI diagnostics go to standard
error, which the systemd service below records with the script's timestamped
status lines in the journal.

.. code-block:: bash

   #!/usr/bin/env bash
   set -euo pipefail
   umask 077

   BACKUP_DIRECTORY="${BACKUP_DIRECTORY:-/var/backups/postgresql}"
   PGPASSFILE="${PGPASSFILE:-${HOME:-/var/lib/pgbackup}/.pgpass}"
   export PGPASSFILE

   STARTED_AT="$(date -u '+%Y%m%dT%H%M%SZ')"
   START_EPOCH="$(date +%s)"
   RUN_DIR=''
   PARTIAL_PATH=''
   BACKUP_PATH=''
   BACKUP_BYTES=''
   KEEP_LOCAL=0
   SKIPPED=0

   log() {
       printf '%s [%s] %s\n' \
           "$(date -u '+%Y-%m-%dT%H:%M:%SZ')" "$1" "$2"
   }

   fail() {
       log ERROR "$1"
       exit "${2:-1}"
   }

   finish() {
       local status=$?
       trap - EXIT
       local duration=$(( $(date +%s) - START_EPOCH ))

       if (( SKIPPED )); then
           : # The earlier log line explains why this run was skipped.
       elif (( status == 0 )); then
           log INFO "event=backup_completed duration_seconds=${duration}"
       else
           log ERROR "event=backup_failed exit_code=${status} duration_seconds=${duration}"
           if (( KEEP_LOCAL )) && [[ -n "$BACKUP_PATH" && -f "$BACKUP_PATH" ]]; then
               log ERROR "event=local_backup_retained path=${BACKUP_PATH}"
           fi
           if [[ -n "${ALERT_EMAIL:-}" ]]; then
               if command -v mailx >/dev/null 2>&1; then
                   printf 'PostgreSQL backup failed with exit code %s on %s.\n' \
                       "$status" "$(hostname -f 2>/dev/null || hostname)" \
                       | mailx -s 'PostgreSQL backup failed' "$ALERT_EMAIL" \
                       || log WARNING 'event=failure_notification_failed'
               else
                   log WARNING 'event=failure_notification_skipped reason=mailx_not_installed'
               fi
           fi
       fi

       if [[ -n "$PARTIAL_PATH" ]]; then
           rm -f -- "$PARTIAL_PATH" || true
       fi
       if [[ -n "$RUN_DIR" ]]; then
           rmdir -- "$RUN_DIR" >/dev/null 2>&1 || true
       fi
       exit "$status"
   }
   trap finish EXIT

   : "${DB_HOST:?Set DB_HOST in backup.env}"
   : "${DB_PORT:=5432}"
   : "${DB_NAME:?Set DB_NAME in backup.env}"
   : "${DB_USER:?Set DB_USER in backup.env}"
   : "${S3_BUCKET:?Set S3_BUCKET in backup.env}"
   : "${S3_PREFIX:?Set S3_PREFIX in backup.env}"

   [[ -d "$BACKUP_DIRECTORY" && -w "$BACKUP_DIRECTORY" ]] \
       || fail "event=backup_directory_unavailable path=${BACKUP_DIRECTORY}"
   [[ -r "$PGPASSFILE" ]] || fail 'event=postgres_password_file_unreadable'
   PGPASS_MODE="$(stat -c '%a' -- "$PGPASSFILE")" \
       || fail 'event=postgres_password_file_stat_failed'
   (( (8#$PGPASS_MODE & 077) == 0 )) \
       || fail 'event=postgres_password_file_permissions_too_open'

   for required_command in pg_dump pg_restore aws flock; do
       command -v "$required_command" >/dev/null 2>&1 \
           || fail "event=required_command_missing command=${required_command}"
   done

   exec 9>"${BACKUP_DIRECTORY}/.pg-backup.lock"
   if ! flock -n 9; then
       SKIPPED=1
       log WARNING 'event=backup_skipped reason=another_run_is_active'
       exit 75
   fi

   log INFO "event=backup_started database=${DB_NAME}"
   RUN_DIR="$(mktemp -d "${BACKUP_DIRECTORY}/.pg-backup.XXXXXXXX")"
   RUN_TOKEN="${RUN_DIR##*.pg-backup.}"
   BACKUP_NAME="${DB_NAME}_${STARTED_AT}_${RUN_TOKEN}.dump"
   PARTIAL_PATH="${RUN_DIR}/${BACKUP_NAME}.partial"
   BACKUP_PATH="${BACKUP_DIRECTORY}/${BACKUP_NAME}"
   S3_KEY="${S3_PREFIX%/}/${DB_NAME}/${BACKUP_NAME}"
   S3_URI="s3://${S3_BUCKET}/${S3_KEY}"

   if ! pg_dump --no-password \
       --host="$DB_HOST" \
       --port="$DB_PORT" \
       --username="$DB_USER" \
       --dbname="$DB_NAME" \
       --format=custom \
       --file="$PARTIAL_PATH"; then
       fail 'event=pg_dump_failed'
   fi

   [[ -s "$PARTIAL_PATH" ]] || fail 'event=backup_archive_empty'
   if ! pg_restore --list "$PARTIAL_PATH" >/dev/null; then
       fail 'event=backup_archive_validation_failed'
   fi
   BACKUP_BYTES="$(stat -c '%s' -- "$PARTIAL_PATH")" \
       || fail 'event=backup_size_read_failed'
   mv -- "$PARTIAL_PATH" "$BACKUP_PATH" \
       || fail 'event=local_backup_finalize_failed'
   PARTIAL_PATH=''
   KEEP_LOCAL=1
   rmdir -- "$RUN_DIR" || fail 'event=temporary_directory_cleanup_failed'
   RUN_DIR=''
   log INFO "event=backup_validated size_bytes=${BACKUP_BYTES}"

   if ! aws s3 cp "$BACKUP_PATH" "$S3_URI" --only-show-errors; then
       fail 'event=s3_upload_failed'
   fi
   REMOTE_BYTES="$(aws s3api head-object \
       --bucket "$S3_BUCKET" \
       --key "$S3_KEY" \
       --query ContentLength \
       --output text)" || fail 'event=s3_head_object_failed'
   [[ "$REMOTE_BYTES" == "$BACKUP_BYTES" ]] \
       || fail 'event=s3_size_verification_failed'

   log INFO "event=backup_uploaded destination=${S3_URI} size_bytes=${BACKUP_BYTES}"
   rm -- "$BACKUP_PATH" || fail 'event=local_backup_cleanup_failed'
   KEEP_LOCAL=0
   BACKUP_PATH=''

The ``pg_restore --list`` check verifies that PostgreSQL can read the archive
catalog; it does not prove that every object will restore. AWS CLI version 2
validates upload checksums, while the ``head-object`` check above confirms the
object exists with the expected size. Neither check replaces a scheduled
restore into an isolated database. The ``mailx`` notification is optional and
best-effort; monitor the service result and journal even when email is
configured. PostgreSQL roles and tablespaces are cluster-wide objects and are
not included in a single-database ``pg_dump``; back them up separately when
the recovery plan requires them.

Run the script from a systemd one-shot service so standard output and error
are stored in the journal. A minimal ``/etc/systemd/system/pg-backup.service``
is:

.. code-block:: ini

   [Unit]
   Description=PostgreSQL backup to Amazon S3

   [Service]
   Type=oneshot
   User=pgbackup
   Group=pgbackup
   EnvironmentFile=/etc/pg-backup/backup.env
   Environment=HOME=/var/lib/pgbackup
   StandardOutput=journal
   StandardError=journal
   UMask=0077
   ExecStart=/usr/local/sbin/pg-backup-s3.sh

Schedule it with ``/etc/systemd/system/pg-backup.timer``:

.. code-block:: ini

   [Unit]
   Description=Daily PostgreSQL backup

   [Timer]
   OnCalendar=*-*-* 02:30:00
   Persistent=true
   RandomizedDelaySec=10m

   [Install]
   WantedBy=timers.target

Load the units, enable the timer, and inspect the next run and recent result:

.. code-block:: bash

   sudo systemctl daemon-reload
   sudo systemctl enable --now pg-backup.timer
   systemctl list-timers pg-backup.timer
   journalctl -u pg-backup.service --since today

Amazon S3 retention and recovery
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Use an S3 bucket with encryption enabled, restricted access, and a lifecycle
policy that matches the required retention. S3 Versioning can help recover
from an accidental overwrite or delete, but it stores full object versions
and adds storage cost. In a versioned bucket, expiring a current object can
create a delete marker while older versions remain; configure noncurrent
version expiration separately if policy requires those copies to be removed.
Versioning alone is not an immutable or off-account backup.

Lifecycle policies can transition older backups to a lower-cost storage class,
expire current objects after the approved retention period, expire noncurrent
versions in versioned buckets, and abort incomplete multipart uploads. Review
the complete rule against the retention requirement before enabling deletion;
S3 Lifecycle actions run asynchronously. Use S3 Object Lock or a separately
controlled account when the recovery plan requires protection from privileged
deletion or account compromise.

Custom-format archives are already compressed by ``pg_dump``; avoid wrapping
them in another compression layer unless a measured need justifies it. Keep a
restore procedure and test it on a schedule. A basic restore test into a new
database is:

.. code-block:: bash

   createdb -T template0 RESTORED_DB_NAME
   pg_restore --exit-on-error --dbname=RESTORED_DB_NAME DB_NAME.dump

For production recovery, also verify required roles, extensions, permissions,
row counts or application invariants, and restore duration. Record the test
result against the database's RPO and RTO. The broader :doc:`backup and
disaster recovery guidance <../devops/backup_recovery>` covers protected
copies, recovery planning, and restore exercises.

For an S3 restore exercise, first download a selected object into a private
staging directory, then restore that downloaded copy:

.. code-block:: bash

   aws s3 cp \
       s3://example-database-backups/postgres/appdb/BACKUP_FILE.dump \
       /secure/restore/DB_NAME.dump
   createdb -T template0 RESTORED_DB_NAME
   pg_restore --exit-on-error --dbname=RESTORED_DB_NAME /secure/restore/DB_NAME.dump

Related Topics
--------------

- :doc:`Linux Administration and Log Management <../devops/linux/administration_fundamentals>`
- :doc:`Monitoring, Logging, and Observability <../devops/observability>`
- :doc:`AWS operations <../devops/aws/index>`
- :doc:`Data Management, Backup, and Disaster Recovery <../devops/backup_recovery>`
- :doc:`PostGIS <post_gis>`
- :doc:`Uninstall PostgreSQL on RHEL-family Linux <uninstall_from_rhel>`
- :doc:`DevSecOps and Software Supply Chain Security <../devops/security>`
- `Official PostgreSQL client reference
  <https://www.postgresql.org/docs/current/reference-client.html>`__
- `Official PostgreSQL backup and restore guide
  <https://www.postgresql.org/docs/current/backup.html>`__
- `pg_dump reference <https://www.postgresql.org/docs/current/app-pgdump.html>`__
- `pg_restore reference <https://www.postgresql.org/docs/current/app-pgrestore.html>`__
- `PostgreSQL password file <https://www.postgresql.org/docs/current/libpq-pgpass.html>`__
- `AWS CLI S3 cp reference <https://docs.aws.amazon.com/cli/latest/reference/s3/cp.html>`__
- `S3 Versioning <https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html>`__
- `S3 Lifecycle configuration <https://docs.aws.amazon.com/AmazonS3/latest/userguide/intro-lifecycle-rules.html>`__

.. toctree::
   :maxdepth: 2
   :caption: PostgreSQL Topics
   :hidden:

   post_gis
   uninstall_from_rhel
