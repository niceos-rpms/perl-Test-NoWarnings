%bcond_without perl_Test_NoWarnings_enables_stack_trace

Name:           perl-Test-NoWarnings
Version:        1.06
Release:        1%{?dist}
Summary:        Ensure no warnings were emitted during tests
Summary(ru):    Проверка отсутствия предупреждений при выполнении тестов
License:        LGPL-2.1-or-later
URL:            https://metacpan.org/release/Test-NoWarnings
Source0:        https://cpan.metacpan.org/authors/id/H/HA/HAARG/Test-NoWarnings-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

BuildRequires:  perl(Carp)
BuildRequires:  perl(Exporter)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::Builder) >= 0.86
BuildRequires:  perl(warnings)

BuildRequires:  perl(Config)
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More) >= 0.47
BuildRequires:  perl(Test::Tester) >= 0.107

%if %{with perl_Test_NoWarnings_enables_stack_trace}
BuildRequires:  perl(Devel::StackTrace)
Suggests:       perl(Devel::StackTrace)
%endif

%description
Test::NoWarnings captures warnings emitted during test execution and
automatically adds a final check that fails if any warnings were produced.
This helps keep test suites clean and prevents unnoticed regressions.

%description -l ru
Test::NoWarnings предназначен для обеспечения «чистых» тестов без предупреждений.
Модуль перехватывает warnings, возникшие во время выполнения тестов, и
автоматически добавляет финальную проверку, которая падает, если были
выданы предупреждения. Это помогает не пропускать регрессии и поддерживать
тесты в аккуратном состоянии.

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
BuildArch:      noarch
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Tests shipped with %{name}. Execute them with:
"%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Набор тестов для %{name}. Запуск:
«%{_libexecdir}/%{name}/test».

%prep
%autosetup -n Test-NoWarnings-%{version}

# RU: Исправляем shebang в тестах и делаем их исполняемыми.
# EN: Fix test shebangs and make them executable.
for F in t/*.t; do
    %{__perl} -i -MConfig -ple \
      'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$F"
    chmod 0755 "$F"
done

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} %{buildroot}

# RU: Устанавливаем тесты отдельно для пост-инсталляционного запуска.
# EN: Install tests separately for optional post-install execution.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/t

cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
cd %{_libexecdir}/%{name} || exit 1
exec prove -I . -r -j "$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)" t
EOF
chmod 0755 %{buildroot}%{_libexecdir}/%{name}/test

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes README

%files tests
%{_libexecdir}/%{name}

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.06-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
