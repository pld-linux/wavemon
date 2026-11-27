Summary:	Monitoring application for wireless network devices
Summary(pl.UTF-8):	Narzędzie monitorujące dla urządzeń sieci bezprzewodowych
Name:		wavemon
Version:	0.9.7
Release:	1
License:	GPL v3+
Group:		Applications/Networking
Source0:	https://github.com/uoaerg/wavemon/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	04e8c9632e69b249f636968f5687c802
URL:		https://github.com/uoaerg/wavemon
BuildRequires:	libcap-devel
BuildRequires:	libnl-devel >= 1:3.2.22
BuildRequires:	ncurses-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Monitoring application for wireless network devices.

%description -l pl.UTF-8
Narzędzie monitorujące dla urządzeń sieci bezprzewodowych.

%prep
%setup -q

%build
%configure \
	--with-libcap
# Makefile uses ?=, so the rpm flags exported in the environment would hide
# the ncurses/libnl flags configure appended to the same variables.
env -u CFLAGS -u CPPFLAGS -u LDFLAGS %{__make}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_mandir}/man{1,5}

%{__make} install-binaries \
	DESTDIR=$RPM_BUILD_ROOT

cp -p wavemon.1 $RPM_BUILD_ROOT%{_mandir}/man1
cp -p wavemonrc.5 $RPM_BUILD_ROOT%{_mandir}/man5

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc README.md
%attr(755,root,root) %{_bindir}/wavemon
%{_mandir}/man1/wavemon.1*
%{_mandir}/man5/wavemonrc.5*
