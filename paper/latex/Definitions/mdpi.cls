%% ---------------------------------------------------------------------------
%% Definitions/mdpi.cls
%%
%% Compatibility shim for the MDPI (JMSE) article template.
%%
%% The official mdpi.cls is not distributed with this repository and could not
%% be retrieved in the offline build environment (no network access).  This
%% shim reproduces the macro interface used by main.tex on top of the standard
%% LaTeX article class so that the manuscript can be compiled and proofread.
%%
%% TODO: before submission, replace this file with the official MDPI class
%%       (mdpi.cls and mdpi.bst from https://www.mdpi.com/authors/latex) and
%%       rebuild.  The class options and metadata macros used by main.tex are
%%       identical, so only the bibliography style needs to be switched.
%% ---------------------------------------------------------------------------
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{Definitions/mdpi}[2026/12/05 v0.1 MDPI-compatible shim]

% Class options used by the official template.  They are accepted here so that
% main.tex does not need to change when the official class is restored.
\DeclareOption{journal}{}
\DeclareOption{article}{}
\DeclareOption{submit}{}
\DeclareOption{english}{}
\DeclareOption{pdftex}{}
\DeclareOption{moreauthors}{}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{article}}
\ProcessOptions\relax

\LoadClass[11pt,a4paper]{article}

% Page geometry approximating the MDPI single-column proof layout.
\RequirePackage{geometry}
\geometry{a4paper,left=2.3cm,right=2.3cm,top=2.4cm,bottom=2.4cm}

% ---------------------------------------------------------------------------
% Metadata macros (same names and argument orders as the official template).
% ---------------------------------------------------------------------------
\def\mdpi@title{}\def\mdpi@author{}\def\mdpi@affil{}
\def\mdpi@abstract{}\def\mdpi@keywords{}
\def\mdpi@received{}\def\mdpi@accepted{}\def\mdpi@published{}

\newcommand{\Title}[1]{\def\mdpi@title{#1}}
\newcommand{\Author}[1]{\def\mdpi@author{#1}}
\newcommand{\Affiliations}[1]{\def\mdpi@affil{#1}}
\newcommand{\Abstract}[1]{\def\mdpi@abstract{#1}}
\newcommand{\Keywords}[1]{\def\mdpi@keywords{#1}}
\newcommand{\JEL}[1]{}
\newcommand{\Received}[1]{\def\mdpi@received{#1}}
\newcommand{\Accepted}[1]{\def\mdpi@accepted{#1}}
\newcommand{\Published}[1]{\def\mdpi@published{#1}}
\newcommand{\firstpage}[1]{}
\newcommand{\firstnote}[1]{}
\newcommand{\corres}[1]{}
\newcommand{\reftitle}[1]{\renewcommand{\refname}{#1}}

% Back-matter macros used by the MDPI template; they typeset in place.
\newcommand{\authorcontributions}[1]{\par\medskip\noindent\textbf{Author Contributions:} #1}
\newcommand{\funding}[1]{\par\medskip\noindent\textbf{Funding:} #1}
\newcommand{\conflictsofinterest}[1]{\par\medskip\noindent\textbf{Conflicts of Interest:} #1}
\newcommand{\sampleavailability}[1]{\par\medskip\noindent\textbf{Sample Availability:} #1}

% Title block: title, authors, affiliations, abstract, keywords.
\renewcommand{\maketitle}{%
  \begin{center}
    {\LARGE\bfseries \mdpi@title\par}\vspace{10pt}
    {\large \mdpi@author\par}\vspace{4pt}
    {\small \mdpi@affil\par}
  \end{center}
  \vspace{4pt}
  \noindent\rule{\textwidth}{0.6pt}\par
  \vspace{6pt}
  {\small\noindent\textbf{Abstract:} \mdpi@abstract\par}
  \vspace{4pt}
  {\small\noindent\textbf{Keywords:} \mdpi@keywords\par}
  \vspace{10pt}
}

\endinput
