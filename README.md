# scripts

SPOS labs.
Environment: WSL 2 (Ubuntu).

## Lab 1: Git and SSH setup
Configured GitHub account, generated SSH key (`id_ed25519`), and set up global Git user name and email.

![Lab 1 SSH](screenshots/lab1_ssh.png)

## Lab 2: Bash script
Created `count_files.sh` to count files, directories, and symlinks in a given folder (default is `/etc`).

Run: `bash ./count_files.sh /etc`

![Lab 2 Script](screenshots/lab2_script.png)

## Lab 3: GitHub repository and CI
Initialized local Git repo, added `.gitignore` and `README.md`, pushed everything to GitHub. Also added a basic GitHub Actions workflow (`syntax-check.yml`) to check the script syntax with `bash -n`.

![Lab 3 GitHub](screenshots/lab3_github.png)

## Lab 4: RPM packaging basics
Prepared a basic RPM spec file (`rpm-lab/count-files.spec`) for `count_files.sh` and verified its metadata with `rpmspec` in WSL 2 (Ubuntu).
