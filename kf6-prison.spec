#
# Conditional build:
%bcond_with	tests		# build with tests
%define		kdeframever	6.32
%define		qtver		5.15.2
%define		kfname		prison

Summary:	A barcode abstraction layer
Name:		kf6-%{kfname}
Version:	6.32.0
Release:	1
License:	LGPL v2.1+
Group:		X11/Libraries
Source0:	https://download.kde.org/stable/frameworks/%{kdeframever}/%{kfname}-%{version}.tar.xz
# Source0-md5:	df5d5a0950d7270be5020dbf3b897c70
URL:		http://www.kde.org/
BuildRequires:	Qt6Core-devel >= %{qtver}
BuildRequires:	Qt6Gui-devel >= %{qtver}
BuildRequires:	Qt6Multimedia-devel >= %{qtver}
BuildRequires:	Qt6Test-devel >= %{qtver}
BuildRequires:	Qt6Widgets-devel >= %{qtver}
BuildRequires:	cmake >= 3.16
BuildRequires:	hspell-devel
BuildRequires:	hunspell-devel
BuildRequires:	kf6-extra-cmake-modules >= %{version}
BuildRequires:	libdmtx-devel
BuildRequires:	ninja
BuildRequires:	qrencode-devel
BuildRequires:	rpmbuild(macros) >= 1.164
BuildRequires:	tar >= 1:1.22
BuildRequires:	xz
BuildRequires:	zlib-devel
BuildRequires:	zxing-cpp-nu-devel >= 1.2.0
Requires:	kf6-dirs
#Obsoletes:	kf5-%{kfname} < %{version}
%requires_eq_to Qt6Core Qt6Core-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		qt6dir		%{_libdir}/qt6

%description
Prison has a Prison::AbstractBarcode, which is the base class for the
actual barcode generators, currently Prison::QRCodeBarcode and
Prison::DataMatrixBarcode are the two implemented barcode generators.

Prison currently ships a BarcodeWidget, which is a QWidget with a
barcode painted upon, as well as a BarcodeItem, which is a
QGraphicsItem with a barcode painted upon.

%description -l pl.UTF-8
Prison ma Prison::AbstractBarcode, która jest klasą bazową dla
generatorów kodów paskowych. Obecnie są dwie implementacje:
Prison::QRCodeBarcode i Prison::DataMatrixBarcode.

Prison dostarcza też BarcodeWidget, ktory jest QWidget-em z
namalowanym na nim kodem paskowym, a także BarcodeItem, który jest
podklasą QGraphicsItem, też z narysowanym kodem paskowym.

%package devel
Summary:	Header files for %{kfname} development
Summary(pl.UTF-8):	Pliki nagłówkowe dla programistów używających %{kfname}
Group:		X11/Development/Libraries
Requires:	%{name} = %{version}-%{release}
#Obsoletes:	kf5-%{kfname}-devel < %{version}

%description devel
Header files for %{kfname} development.

%description devel -l pl.UTF-8
Pliki nagłówkowe dla programistów używających %{kfname}.

%prep
%setup -q -n %{kfname}-%{version}

%build
%cmake -B build \
	-G Ninja \
	%{!?with_tests:-DBUILD_TESTING=OFF} \
	-DKDE_INSTALL_USE_QT_SYS_PATHS=ON

%ninja_build -C build

%if %{with tests}
%ninja_build -C build test
%endif


%install
rm -rf $RPM_BUILD_ROOT
%ninja_install -C build

%clean
rm -rf $RPM_BUILD_ROOT

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%{_datadir}/qlogging-categories6/prison.categories
%ghost %{_libdir}/libKF6Prison.so.6
%{_libdir}/libKF6Prison.so.*.*
%ghost %{_libdir}/libKF6PrisonScanner.so.6
%{_libdir}/libKF6PrisonScanner.so.*.*
%{_libdir}/qt6/qml/org/kde/prison
%{_datadir}/qlogging-categories6/prison.renamecategories

%files devel
%defattr(644,root,root,755)
%{_includedir}/KF6/Prison
%{_libdir}/cmake/KF6Prison
%{_libdir}/cmake/KF6PrisonScanner
%{_libdir}/libKF6Prison.so
%{_includedir}/KF6/PrisonScanner
%{_libdir}/libKF6PrisonScanner.so
