# scripts

Lab works for the "System Programming and OS Administration" course.
Environment: WSL 2 (Ubuntu).

## Lab 1: Git and SSH setup
Configured GitHub account, generated SSH key (`id_ed25519`), and set up global Git user name and email.

![Lab 1 SSH](screenshots/lab1_script.png)

## Lab 2: Bash script
Created `count_files.sh` to count files, directories, and symlinks in a given folder (default is `/etc`).

Run:
```bash
./count_files.sh /etc
##Lab 3: GitHub repository and CI
Initialized local Git repo, added .gitignore and README.md, pushed everything to GitHub. Also added a basic GitHub Actions workflow (syntax-check.yml) to check the script syntax with bash -n.
