source("renv/activate.R")

dyn.load(system("find /usr/lib -name libjvm.so", intern = TRUE)[1])

library(tidyverse) |> suppressPackageStartupMessages()
library(glue)
library(edstr)
library(openxlsx2)

options(
  duckdb.enable_rstudio_connection_pane = TRUE,
  java.parameters = "-Xmx8g",
  openxlsx2.maxWidth = 60
)

proj <- "riluzole"

set_coltypes <- \(...) {

  cols(
    id_entrepot = "c",
    id_sej = "c",
    id_pat = "c",
    id_iep = "c",
    id_ipp = "c",
    pat_sexe = "f",
    doc_uf_code = "c",
    ...
  )

}
