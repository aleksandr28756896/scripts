Name:           count-files
Version:        1.0
Release:        1%{?dist}
Summary:        Script to count regular files, dirs and symlinks

License:        MIT
URL:            https://github.com/aleksandr28756896/scripts
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
Requires:       bash
Requires:       coreutils
Requires:       findutils

%description
A Bash script that counts regular files, directories and symbolic links in a given directory (/etc by default).

%prep
%setup -q

%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 count_files.sh %{buildroot}%{_bindir}/count_files

%files
%{_bindir}/count_files

%changelog
* Sun Dec 20 2026 Oleksandr <email@example.com> - 1.0-1
- Initial package release
