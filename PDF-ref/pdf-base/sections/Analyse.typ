#let analyse(rep, oicana-image) = {
  heading(level: 1)[Analysis]
  par[This table will replicate the table entered into the application.]

  grid(
    columns: (1fr, 1fr, 1fr),
    gutter: 6pt,
    ..rep.items.map(item => block(
      stroke: 0.5pt + gray,
      inset: 4pt,
      radius: 2pt,
      width: 100%,
      [
        *#item.ID* \
        #item.InDate \
        #item.BrDate
      ]
    ))
  )

  figure(
    oicana-image("stamp_image"),
    caption: [Stamp],
  )
}