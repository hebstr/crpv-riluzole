edstr_config(dest_dir = "data",
             dest_filename = proj,
             replace = "config/str.RData",
             text = "doc_texte")

edstr_import(query = glue("scripts/{proj}_query.sql"),
             user = "edbm",
             password = "edbm_prod12",
             load = FALSE)

edstr_clean(load = TRUE)

riluzole_clean <-
riluzole_clean |>
  mutate(
    across(matches("^(id|doc)_"), as.character),
    across(matches("date"), as.Date),
    pat_age = round(pat_age, 1)
  )

edstr_extract(
  concepts = list(pemphigo = "pe[nm]+(f|ph)i?g", riluzole = "rilu"),
  intersect = TRUE,
  id = "id_entrepot",
  group = "id_ipp"
)

edstr_view(
  data = riluzole_clean,
  pattern = "pe[nm]+(f|ph)i?g\\w+",
  id = "id_entrepot"
)
