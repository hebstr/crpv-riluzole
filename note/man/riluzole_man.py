import os
import pandas as pd
import streamlit as st
from streamlit.components.v1 import html
# from function import check_password

# if not check_password("secrets_crpv.toml") : st.stop()

### INPUT ----------------------------------------------------------------------

proj = "riluzole"
filename = f"{proj}_man"
title = f"{filename.upper()}"
data_input = "input"
data_output = "output"
text = "doc_texte"
sep = "|"
empty = " "
style = "config/streamlit.css"

names = dict(
    retenu = dict(
        label = "RETENU",
        value = ["oui", "non"]
    ),
    comment = dict(
        label = "COMMENTAIRE_NOTE",
        value = empty
    ),
)

def data_man(mode) :
    return f"note/man/data/{filename}_{mode}.csv"

data = pd.read_csv(data_man(data_input), sep = sep).fillna(empty)

### OUTPUT ---------------------------------------------------------------------

output = data_man(data_output)

if os.path.exists(output) :
    ref = pd.read_csv(output, sep = sep).fillna(empty)
else :
    ref = data.drop([text], axis = 1)

for name in names :
    if name not in ref.columns.tolist() :
        ref.loc[:, name] = empty

### SESSION --------------------------------------------------------------------

st.set_page_config(
    page_title = title,
    layout = "wide"
)

st.markdown(
    f"<style>{open(style).read()}</style>",
    unsafe_allow_html = True
)

ss = st.session_state

def i(var) :
    return ref[var].iloc[ss.doc_index]

def loc() :
    for name in names :
        ref.loc[ss.doc_index, name] = ss[name]

max_index = ref[ref[list(names)[0]] != empty].index.max()

if "doc_index" not in ss :
    ss.doc_index = 0 if pd.isna(max_index) else max_index

n_max = len(ref)

def n_doc(str, align) :
    return f"<p class='doc-number' style='text-align:{align}'>{str}</p>"

for name in names :
    ss[name] = i(name)

def index_id(var) :
    val = names[var]["value"]
    return None if ss[var] not in val else val.index(ss[var])

def key_id(var) : return f"key_{var}"

def set_key(var) :
    val = {v : i for i, v in enumerate(names[var]["value"])}
    ss[key_id(var)] = (
        None if i(var) not in val else i(var)
    ) if names[var]["value"] != empty else i(var)

def set_radio(var, **kwargs) :
    ss[var] = st.radio(
        label = names[var]["label"],
        options = names[var]["value"],
        index = index_id(var),
        key = key_id(var),
        **kwargs
    )

def set_comment(var, **kwargs) :
    ss[var] = st.text_input(
        label = names[var]["label"],
        value = ss[var],
        key = key_id(var),
        **kwargs
    )

def reset() :
    for name in list(names) :
        set_key(name)

def number_change() :
    ss.doc_index = ss.num - 1
    reset()

def save() :
    loc()
    if ss.doc_index < n_max - 1 :
        ss.doc_index += 1
    ref.to_csv(output, index = False, sep = sep)
    reset()

### DOC ------------------------------------------------------------------------

a, b = st.columns([1, 2])

with a :
    st.write(
        f"""
        **ID DOC** : {i("id_entrepot")}\\
        **ID PAT** : {i("id_pat")} -- **IPP** : {i("id_ipp")}\\
        **ID SEJ** : {i("id_sej")} -- **IEP** : {i("id_iep")}\\
        **AGE** : {i("pat_age")} -- **SEXE** : {i("pat_sexe")}
        """
    )

with b :
    st.write(
        f"""
        **DATE ENTRÉE** : {i("sej_date_entree")}\\
        **DATE SORTIE** : {i("sej_date_sortie")}\\
        **UF** : {i("doc_uf_code")} - {i("doc_uf_libelle")}\\
        **TITRE** : {i("doc_titre")}
        """
    )

html(
    html = list(data[text])[ss.doc_index],
    height = 800,
    scrolling = True
)

### SIDEBAR > HEADER -----------------------------------------------------------

st.sidebar.title(title)

a, b, c, d, e = st.sidebar.columns([0.6, 1, 1.7, 1, 0.6])

with b :
    st.html(n_doc(str = "Document", align = "right"))

with c :
    st.number_input(
        label = "Document",
        label_visibility = "collapsed",
        value = int(i("n")),
        min_value = 1,
        max_value = n_max,
        step = 1,
        key = "num",
        on_change = number_change
    )

with d :
    st.html(n_doc(str = f"sur {n_max}", align = "left"))

st.sidebar.divider()

### SIDEBAR > BODY -------------------------------------------------------------

def set_columns(spec) :
    return st.sidebar.columns(spec, vertical_alignment = "top")

a, b = set_columns([1, 1])

with a :
    set_radio("retenu")
with b :
    set_comment("comment")

st.sidebar.button(
    label = "**ENREGISTRER ET PASSER AU SUIVANT**",
    use_container_width = True,
    on_click = save,
)

st.sidebar.divider()

### SIDEBAR > FOOTER -----------------------------------------------------------

hl_vars = dict(CONCEPTS = "concept", TEXTE = "extract")

for item, value in hl_vars.items() :
    st.sidebar.html(
        f"""
        <p class='text-spanner'>{item}</p>
        <p class='hl-{value}'>{i(value)}</p>
        """
    )
