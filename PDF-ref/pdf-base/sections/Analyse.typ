#let analyse(rep) = {
  heading(level: 1)[Analysis]
  par[This table will replicate the table entered into the application.]
  figure(
    table(
      columns: 3,
      align: (left, right, right),
      table.header([Object ID], [Install Date], [Broke Date]),
      ..for item in rep.items {
        (item.ID, item.InDate, item.BrDate)
      }
    ),
    caption: [rep.title],
  )
}