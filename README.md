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

## Lab 4: RPM package
Prepared a basic RPM spec file (`rpm-lab/count-files.spec`) for `count_files.sh`, built the RPM package (`count-files-1.0-1.noarch.rpm`) in WSL 2 (Ubuntu) using `rpmbuild -ba`, and verified it with `rpm -qip` and `rpm -qlp`.

![Lab 4 RPM verification](screenshots/lab4_rpm.png)

## Lab 5: DEB package
Built a Debian package (`count-files_1.0-1_all.deb`) in WSL 2 (Ubuntu) using `dpkg-buildpackage -us -uc -b`, verified its metadata and contents with `dpkg -I` and `dpkg -c`, and tested execution and removal.

![Lab 5 DEB metadata and contents](screenshots/lab5_deb_info.png)
![Lab 5 DEB run and removal](screenshots/lab5_deb_run_remove.png)

## Lab 6: GitHub Actions for building packages
Configured a GitHub Actions workflow (`.github/workflows/build-packages.yml`) to automatically build `count-files` RPM and DEB packages on push to `main` and upload them as artifacts.

![Lab 6 GitHub Actions](screenshots/lab6_actions.png)

## Lab 7: Docker environment for Jenkins
Created `jenkins/master/Dockerfile`, `jenkins/agent/Dockerfile`, and `docker-compose.yml`, then started `jenkins-master` on port `8080` using `docker compose up -d` in WSL 2 (Ubuntu).

![Lab 7 Jenkins containers](screenshots/lab7_jenkins.png)

## Lab 8: Jenkins Pipeline
Added `Jenkinsfile` in the repository root and configured the `count-files-pipeline` job (`Pipeline script from SCM`, branch `*/main`). The pipeline runs script checks, builds RPM and DEB packages in Docker containers (`fedora:latest`, `ubuntu:latest`), tests installation (`oraclelinux:8`, `ubuntu:latest`), and archives artifacts.

![Lab 8 Jenkins Pipeline](screenshots/lab8_pipeline.png)
![Lab 8 Jenkins Pipeline](screenshots/lab8_artifacts.png)
