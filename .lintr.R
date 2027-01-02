linters <- lintr::linters_with_defaults(
  line_length_linter = lintr::line_length_linter(length = 200L),
  commented_code_linter = NULL,
  object_name_linter = NULL,
  indentation_linter = NULL
)

options(repr.plot.bg = "transparent")


line_length_linter(length = 200L, ignore_string_bodies = FALSE)
