source("renv/activate.R")

dyn.load(system("find /usr/lib -name libjvm.so", intern = TRUE)[1])

# install.packages("pak")
# pak::pkg_install("git::https://codeberg.org/hebstr/edstr", dependencies = TRUE)
# pak::pkg_install("git::https://codeberg.org/hebstr/hebstr", dependencies = TRUE)

# si renv déjà initié
# renv::install("git::https://codeberg.org/hebstr/edstr.git", dependencies = TRUE)
# renv::install("git::https://codeberg.org/hebstr/hebstr.git", dependencies = TRUE)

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
