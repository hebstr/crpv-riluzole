dyn.load(system("find /usr/lib -name libjvm.so", intern = TRUE)[1])

library(tidyverse)
library(glue)
library(edstr)
library(openxlsx2)

options(duckdb.enable_rstudio_connection_pane = TRUE,
        java.parameters = "-Xmx8g",
        openxlsx2.maxWidth = 60)

proj <- "riluzole"
