linters <- lintr::linters_with_defaults(
  line_length_linter = lintr::line_length_linter(length = 200L),
  commented_code_linter = NULL
)
