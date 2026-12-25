options(repr.plot.bg = "transparent")

setHook("before.plot.new", function() {
  if (grDevices::dev.cur() > 1L) {
    graphics::par(
      fg = "white",
      col = "white",
      col.axis = "white",
      col.lab = "white",
      col.main = "white",
      col.sub = "white"
    )
  }
})
