linters <- lintr::linters_with_defaults(
  line_length_linter = lintr::line_length_linter(length = 200L),
  commented_code_linter = NULL,
  object_name_linter = NULL
)

options(repr.plot.bg = "transparent")

setHook("before.plot.new", function() {
  par(fg = "white", col.axis = "white", col.lab = "white", col.main = "white")
})

line_length_linter(length = 200L, ignore_string_bodies = FALSE)
