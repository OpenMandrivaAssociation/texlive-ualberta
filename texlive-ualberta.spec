%global tl_name ualberta
%global tl_revision 78431

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.0.0
Release:	%{tl_revision}.1
Summary:	A LaTeX template for the University of Alberta
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/ualberta
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ualberta.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/ualberta.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a comprehensive template designed to meet the
formatting requirements of the University of Alberta (
https://www.ualberta.ca/en/graduate-studies/resources/graduate-
students/thesis-preparation-requirements-deadlines/index.html) for MSc
and PhD theses. It provides a structured and customizable framework that
ensures compliance with university guidelines while allowing flexibility
in document formatting.

