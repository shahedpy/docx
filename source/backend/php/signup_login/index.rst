.. _php-signup-login:

PHP Signup, Login, and Profile Pictures
=======================================

Build a browser-based signup and login application with PHP, MySQL, PDO, and
Bootstrap 5. A user can create an account with an optional picture, log in,
view their own profile, and log out. The project applies
:ref:`password authentication <authentication-password>` and
:ref:`server-side sessions <authentication-session>` to HTML forms.

Prerequisites
-------------

- PHP 8.2 or newer with PDO MySQL, Fileinfo, GD with JPEG and PNG support,
  sessions, and Argon2id support.
- A local MySQL or MariaDB server and a database administrator account for
  creating the practice database and a restricted application user.
- A browser and basic familiarity with :doc:`HTML form requests <../../api_architecture>`
  and :doc:`SQL statements </sql/index>`.

1. Lay Out the Application
--------------------------

Use ``public/`` as the web root. Keep connection and session setup in
``app/`` and give the PHP process write access to ``var/avatars/``.

.. code-block:: text

   php_signup_login/
   ├── app/                 Shared connection and session setup
   ├── public/              Signup, login, profile, avatar, and logout
   └── var/avatars/         Private upload directory

2. Create the Database and App User
-----------------------------------

Run the following statements in a MySQL or MariaDB client as a database
administrator. Replace ``your_local_password`` with a generated password.

.. code-block:: sql

   CREATE DATABASE auth_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   USE auth_db;

   CREATE TABLE users (
       id INT NOT NULL AUTO_INCREMENT PRIMARY KEY,
       fname VARCHAR(255) NOT NULL,
       username VARCHAR(255) NOT NULL,
       password VARCHAR(255) NOT NULL,
       pp VARCHAR(255) DEFAULT NULL,
       UNIQUE KEY users_username_unique (username)
   ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

   CREATE USER 'auth_app'@'127.0.0.1' IDENTIFIED BY 'your_local_password';
   GRANT SELECT, INSERT ON auth_db.users TO 'auth_app'@'127.0.0.1';

``users.password`` stores an encoded hash. The unique index enforces username
uniqueness even if two signups reach the database at the same time. The
case-insensitive collation treats ``Alex`` and ``alex`` as the same username.
``users.pp`` stores the generated picture filename when an upload is provided.
Pass the database credentials to PHP through environment variables and use
PDO with native prepared statements.

.. code-block:: php

   <?php

   $pdo = new PDO(
       'mysql:host=127.0.0.1;port=3306;dbname=auth_db;charset=utf8mb4',
       getenv('DB_USER'),
       getenv('DB_PASSWORD'),
       [
           PDO::ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION,
           PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
           PDO::ATTR_EMULATE_PREPARES => false,
       ],
   );

3. Register a User and Store the Picture
----------------------------------------

Build a signup form that collects a full name, username, password, and
optional picture. Use ``method="post"`` and ``enctype="multipart/form-data"``
so PHP receives the picture in ``$_FILES['pp']``. Verify a CSRF token and
validate the text inputs before processing the upload.

.. figure:: assets/php_profile_picture_storage.svg
   :alt: PHP validates and converts the uploaded image to PNG, saves it outside
         the public directory, and stores the generated filename in MySQL.
   :align: center
   :width: 100%
   :class: topic-infographic

   The file stays in private storage while the database stores its filename.

1. Treat ``UPLOAD_ERR_NO_FILE`` as a signup without a picture. For an upload,
   require ``UPLOAD_ERR_OK`` and limit the file to 2 MiB.
2. Use Fileinfo and image dimensions to check for JPEG or PNG content up to
   2048 pixels per side. Decode the image with GD and reject unreadable data.
3. Write a fresh PNG in the private directory and generate its filename with
   ``bin2hex(random_bytes(16)) . '.png'``.
4. Hash the password with Argon2id and use a prepared statement to save the
   account. Pass the generated filename as ``$avatarFilename`` or use
   ``null`` when the user skips the upload.

.. code-block:: php

   <?php

   $hash = password_hash($password, PASSWORD_ARGON2ID);
   $query = $pdo->prepare(
       'INSERT INTO users (fname, username, password, pp) VALUES (?, ?, ?, ?)'
   );
   $query->execute([$name, $username, $hash, $avatarFilename]);

If insertion fails, remove the image created for that signup. A process
interruption between file creation and row insertion can leave an orphan file.
After a successful insert, redirect the browser to ``login.php`` with a
``303 See Other`` response.

4. Log In and Open the Profile
------------------------------

Start the session and check the CSRF token before handling the login form.
Query by username, verify the stored hash, then rotate the session ID before
recording the user ID. Use the same error message for an unknown username and
an incorrect password.

.. code-block:: php

   <?php

   $query = $pdo->prepare('SELECT id, password FROM users WHERE username = ?');
   $query->execute([$username]);
   $user = $query->fetch();

   if ($user === false || !password_verify($password, $user['password'])) {
       $error = 'Invalid username or password.';
   } else {
       if (!session_regenerate_id(true)) {
           throw new RuntimeException('The login session could not be regenerated.');
       }
       $_SESSION = ['user_id' => (int) $user['id']];
       header('Location: home.php', true, 303);
       exit;
   }

.. figure:: assets/php_login_session.svg
   :alt: The browser posts credentials. PHP looks up the MySQL password hash,
         verifies it, rotates the session ID and redirects. The browser sends
         the session cookie on its next request to the profile.
   :align: center
   :width: 100%
   :class: topic-infographic

   The browser carries a session ID while PHP retains the signed-in user's state.

Check the session in both ``home.php`` and ``avatar.php``, and resolve the
account from ``$_SESSION['user_id']``. Escape the name and username with
``htmlspecialchars()`` before displaying them. Serve only the signed-in
account's picture, or show initials when the account has no available image.
Set ``HttpOnly`` and ``SameSite=Lax`` on the session cookie, with ``Secure``
enabled over HTTPS.

5. Log Out
----------

Add a logout button that submits a POST request with a CSRF token. After
validating the token, clear ``$_SESSION``, expire the browser's session
cookie using its original path and domain, and call ``session_destroy()``.
Redirect to ``login.php`` with a ``303 See Other`` response.

6. Verify the Workflow
----------------------

After implementing the handlers, set ``DB_USER`` and ``DB_PASSWORD`` in
the shell environment and run PHP from the project root.

.. code-block:: bash

   php -d upload_max_filesize=2M -d post_max_size=4M -S 127.0.0.1:8000 -t public

Open ``http://127.0.0.1:8000/`` and walk through these cases.

.. list-table::
   :header-rows: 1
   :widths: 48 52

   * - Action
     - Expected result
   * - Sign up with a JPEG or PNG and log in.
     - The profile shows that picture and the correct name and username.
   * - Sign up without a picture.
     - The profile displays initials.
   * - Submit an unsupported image format, or use an existing username.
     - Registration displays an error and inserts no new account.
   * - Try an incorrect password.
     - The login form shows an error and no profile opens.
   * - Log out, then revisit ``home.php`` and ``avatar.php``.
     - Both routes redirect to login.

Troubleshooting
---------------

- **Database connection fails.** Check that MySQL listens on the host and
  TCP port in the PDO connection string. Verify the database name,
  credentials, and grants. Check the PHP server log for details.
- **Valid image is rejected.** Check the file size, dimensions, and PHP's GD
  support. Set ``post_max_size`` above ``upload_max_filesize`` to allow space
  for the multipart form fields. If the whole request exceeds
  ``post_max_size``, PHP discards the form data and the CSRF check fails.
- **PHP cannot store the image.** Confirm ``var/avatars`` exists and that the
  process serving PHP can write to it.

Production Considerations
-------------------------

This app is a local learning project. A public deployment needs HTTPS with
secure cookies, rate limits on signup and login, session expiration, monitoring,
and an account recovery flow where applicable. Configure the production web
root to ``public/`` and give the application process access to the private
upload directory. See :ref:`account verification and recovery
<authentication-account-verification>` and
:doc:`backend web security <../../web_security_threats>`.

References
----------

- `PHP password_hash manual <https://www.php.net/manual/en/function.password-hash.php>`__
- `PHP session_regenerate_id manual <https://www.php.net/manual/en/function.session-regenerate-id.php>`__
- `PHP multipart upload manual <https://www.php.net/manual/en/features.file-upload.post-method.php>`__
- `OWASP File Upload Cheat Sheet <https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html>`__
