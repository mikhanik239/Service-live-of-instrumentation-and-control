// Main document of the Technical report.
// The details below were filled in by the DBV Typst Editor wizard; you can
// change them here whenever you like, they are plain text.
#import "@preview/oicana:0.2.0": setup
#import "sections/Analyse.typ": analyse
#let read-project-file(path) = read(path, encoding: none)
#let (input, oicana-image, oicana-config) = setup(read-project-file)
#import "style.typ": report
#let rep = input.report_data
#analyse(input.report_data)
#show: report.with(
  title: "Livetime of control and measuring device",
  author: "Mikhanik",
  department: "President's Physical and Mathematical Lyceum",
  email: rep.date,
  summary: "",
)

#include "sections/intro.typ"
#include "sections/Analyse.typ"
