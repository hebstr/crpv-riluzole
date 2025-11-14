### INPUT ----------------------------------------------------------------------

df_man_input <-
read_delim(
  file = glue("data/extract/{proj}_extract.csv"),
  col_types = set_coltypes(),
) |>
  arrange(id_pat, sej_date_entree) |>
  mutate(n = row_number())

df_man_input |>
  write_delim(
    delim = "|",
    file = glue("note/man/data/{proj}_man_input.csv")
  )

### OUTPUT ---------------------------------------------------------------------

df_man_output <-
wb_workbook() |>
  hebstr::wb_add_custom(
    sheet = proj,
    data = read_delim(glue("note/man/data/{proj}_man_output.csv"))
  )

# wb_save(df_man_output, file = glue("note/man/data/{proj}_man_output.xlsx"))
