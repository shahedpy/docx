# history
## Clear current session history
To clear the history of the current shell session, you can use the following command:
```bash
history -c
```
This clears the current shell session's history.

## Clear .bash_history File
To clear the `.bash_history` file, which stores the history across sessions, you can use the following command:
```bash
> ~/.bash_history
```
This command redirects nothing (`>`) into the `.bash_history` file, effectively clearing its contents. It will not remove the file itself but will empty it, so the next time you start a shell session, no previous commands will be available from the history file.
