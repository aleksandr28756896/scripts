Name:           count-files
Version:        1.0
Release:        1%{?dist}
Summary:        Simple script to count files, dirs, and symlinks
License:        MIT
Source0:        count_files.sh

%description
Counts files, directories, and symlinks in a target folder.

%install
mkdir -p %{buildroot}/usr/local/bin
install -m 0755 %{SOURCE0} %{buildroot}/usr/local/bin/count_files.sh

%files
/usr/local/bin/count_files.sh
