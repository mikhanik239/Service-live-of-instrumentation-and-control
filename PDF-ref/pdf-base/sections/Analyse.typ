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
    caption: [Test of the table heading.],
  )
  par[Test for image install:]
  figure(
    image("../images/f62aa7c83c511e4f5a88b0f3e85a5b9d.jpg"),
    caption: [Test of the Figure heading.],
  )
}