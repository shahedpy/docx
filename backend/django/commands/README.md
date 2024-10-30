<i class="fab fa-github"></i>
# Django Management Commands Documentation
This guide provides an overview of commonly used Django management commands, organized by functionality. Use these commands to perform administrative tasks such as managing users, running migrations, and testing your application.
---
## 1. Authentication and User Management
Commands related to user management, including creating superusers and changing passwords.
- Create Superuser:
```shell
python manage.py createsuperuser
```
 - Creates an admin user with superuser privileges.

- Change User Password:
```shell
python manage.py changepassword <username>
```
  - Prompts to change the password for a specific user.

## contenttypes
```
remove_stale_contenttypes
```

## django
```
check
```
```
compilemessages
```
```
createcachetable
```
```
dbshell
```
```
diffsettings
```
```
python manage.py dumpdata app_name.User --output users.json
```
```
flush
```
```
inspectdb
```
```
python manage.py loaddata users.json
```
```
makemessages
```
```
makemigrations
```
```
migrate
```
```
sendtestemail
```
```
shell
```
```
showmigrations
```
```
sqlflush
```
```
sqlmigrate
```
```
sqlsequencereset
```
```
squashmigrations
```
```
startapp
```
```
startproject
```
```
test
```
```
testserver
```

## sessions
```
clearsessions
```
## staticfiles
```
collectstatic
```
```
findstatic
```
```
runserver
```
