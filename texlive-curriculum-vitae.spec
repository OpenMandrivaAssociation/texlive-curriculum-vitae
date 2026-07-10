%global tl_name curriculum-vitae
%global tl_revision 75698

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0
Release:	%{tl_revision}.1
Summary:	Lightweight class for CVs
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/curriculum-vitae
License:	apache2
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/curriculum-vitae.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/curriculum-vitae.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a lightweight class file that allows you to typeset CVs and
resumes using LaTeX.

