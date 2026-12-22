#import "@preview/oicana:0.2.0": setup
#let read-project-file(path) = read(path, encoding: none)
#let (input, oicana-image, oicana-config) = setup(read-project-file)

#import "style.typ": report
#import "sections/Analyse.typ": analyse

#let rep = input.report_data

#show: report.with(
  title: "Livetime of control and measuring device",
  author: "Mikhanik",
  department: "President's Physical and Mathematical Lyceum",
  email: rep.date,
  summary: "",
)

#include "sections/intro.typ"
#analyse(rep, oicana-image)