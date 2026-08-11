%define major 1
%define libname %mklibname olecf
%define devname %mklibname olecf -d

Name:		libolecf
Version:	20260526
Release:	1
Source0:	https://github.com/libyal/libolecf/releases/download/%{version}/libolecf-alpha-%{version}.tar.gz
Summary:	Library and tools for accessing files in the OLECF format
URL:		https://github.com/libyal/libolecf
License:	LGPL-3.0
Group:		System/Libraries
BuildRequires:	autoconf automake slibtool
BuildRequires:	pkgconfig(fuse3)
BuildSystem:	autotools
Source100:	libolecf.rpmlintrc

%description
Library and tools for accessing the OLE 2 Compound File (OLECF) format
Resources

%package -n %{libname}
Summary:	Library and tools for accessing files in the OLECF format
Group:		System/Libraries

%description -n %{libname}
Library for accessing the OLE 2 Compound File (OLECF) format
Resources

%package -n %{devname}
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{libname} = %{EVRD}

%description -n %{devname}
Development files (Headers etc.) for %{name}.

Library for accessing the OLE 2 Compound File (OLECF) format
Resources

%prep -a
slibtoolize --force

%files
%{_bindir}/*
%{_mandir}/man1/*.1*

%files -n %{libname}
%{_libdir}/*.so.%{major}*

%files -n %{devname}
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*
%{_mandir}/man3/*.3*
