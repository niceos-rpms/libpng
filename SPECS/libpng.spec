%bcond_with     32bit

Name:           libpng
Version:        1.6.58
Release:        1%{?dist}
Summary:        Library for working with PNG images
Summary(ru):    Библиотека для работы с PNG-изображениями
License:        Libpng
URL:            https://github.com/pnggroup/libpng
Source0:        https://downloads.sourceforge.net/libpng/%{name}-%{version}.tar.xz
Patch0:         https://downloads.sourceforge.net/sourceforge/libpng-apng/libpng-%{version}-apng.patch.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  zlib-devel
BuildRequires:  autoconf automake libtool
%if %{with 32bit}
BuildRequires:  lib32-glibc
BuildRequires:  lib32-gcc
BuildRequires:  lib32-zlib
%endif

Provides:       pkgconfig(libpng)
Provides:       pkgconfig(libpng16)

%description
The libpng library provides functions for reading, writing and processing PNG
image files. It supports various color types and compression features and is
widely used by graphics applications.

%description -l ru
Библиотека libpng предоставляет функции для чтения, записи и обработки файлов
формата PNG. Она поддерживает различные цветовые модели и сжатие данных и широко
используется в графических приложениях.

%package        devel
Summary:        Development files for the libpng library
Summary(ru):    Файлы разработки для библиотеки libpng
Requires:       %{name} = %{version}-%{release}

%description    devel
This subpackage contains headers, pkg-config files and development symlinks
required to build applications that use libpng.

%description -l ru devel
Подпакет devel содержит заголовочные файлы, файлы pkg-config и линковочные
симлинки, необходимые для сборки приложений, использующих libpng.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 --enable-apng --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 --enable-apng --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

# Удаление ненужных файлов / Remove unneeded files
rm -f %{buildroot}%{_libdir}/*.la

%check
#to run make check use "--with check"
%if %{?_with_check:1}%{!?_with_check:0}
make check
%endif

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root,-)
%{_bindir}/pngfix
%{_bindir}/png-fix-itxt
%attr(755,root,root) %{_libdir}/*.so.*
%{_mandir}/man5/*

%files devel
%defattr(-,root,root,-)
%{_bindir}/*-config
%{_includedir}/*
%attr(755,root,root) %{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_mandir}/man3/*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Apr 29 2026 NiceOS Team <support@niceos.ru> - 1.6.58-1
- EN: Update to upstream version 1.6.58.
- RU: Обновление до upstream-версии 1.6.58.


* Wed Apr 29 2026 NiceOS Team <support@niceos.ru> - 1.6.56-1
- EN: Update to upstream version 1.6.56.
- RU: Обновление до upstream-версии 1.6.56.


* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.6.53-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
