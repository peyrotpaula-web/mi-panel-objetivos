import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# CONFIGURACIÓN INICIAL
# =========================================================
st.set_page_config(page_title="Sistema Comercial Grupo", layout="wide")

def limpiar_texto(t):
    return " ".join(str(t).split()).replace(".", "").strip().upper()

# Maestro de Asesores Global (Se mantiene igual)
maestro_asesores = {
    "1115 JORGE ZORRO": "GRANVILLE TRELEW", "1114 FACUNDO BOTAZZI": "FORTECAR SAN NICOLAS",
    "1090 FACUNDO BLAIOTTA": "GRANVILLE JUNIN", "843 JUAN ANDRES SILVA": "FORTECAR TRENQUE LAUQUEN",
    "682 TOMAS VILLAMIL SOUBLE": "PAMPAWAGEN SANTA ROSA", "980 NAVARRO RAFAEL": "PAMPAWAGEN SANTA ROSA",
    "912 NICOLAS MARCHIORI": "FORTECAR SAN NICOLAS", "467 FABIAN LOSCERTALES": "PAMPAWAGEN GENERAL PICO",
    "45 LAURA CASSANITI": "FORTECAR JUNIN", "1051 MARTIN GALOTTI": "FORTECAR OLAVARRIA",
    "784 GUSTAVO RIVAS": "GRANVILLE TRELEW", "899 ELIAS LANGONE": "FORTECAR TRENQUE LAUQUEN",
    "897 CONSTANZA NATTINO": "PAMPAWAGEN GENERAL PICO", "930 NICOLAS SCHNEIDER": "PAMPAWAGEN SANTA ROSA",
    "962 GONZALO EZEQUIEL TORRES": "GRANVILLE COMODORO", "1089 ANGEL AUGUSTO FRANCO": "GRANVILLE TRELEW",
    "1081 GASTON ACTIS": "PAMPAWAGEN SANTA ROSA", "596 MARINO JOAQUIN": "FORTECAR CHIVILCOY",
    "916 MATIAS NICOLAS JACCOUD": "FORTECAR PERGAMINO", "902 AGUSTINA BARRIOS": "FORTECAR OLAVARRIA",
    "1091 NORBERTO ALESSO": "FORTECAR PERGAMINO", "477 CARLOS MANFREDINI": "GRANVILLE SAN NICOLAS",
    "748 HERNAN MAXIMILIANO NOLASCO": "GRANVILLE PERGAMINO", "401 JOSE JUAN": "GRANVILLE JUNIN",
    "409 IGNACIO SOSA": "FORTECAR PERGAMINO", "774 CRISTIAN BRIGNANI": "FORTECAR CHIVILCOY",
    "913 NICOLAS MALDONADO": "GRANVILLE CITROEN SAN NICOLAS", "462 JORGE FERRAIUOLO": "FORTECAR JUNIN",
    "931 JUAN IGNACIO SORAIZ": "FORTECAR OLAVARRIA", "648 VALENTINA DIAZ REBICHINI": "PAMPAWAGEN GENERAL PICO",
    "977 OLIVIA ZUCARELLI": "OPENCARS JUNIN", "1004 JOSE LUIS CIARROCCHI": "FORTECAR JUNIN",
    "1097 NICOLAS CIALDO": "FORTECAR CHIVILCOY", "16 DANILO ROBLEDO": "GRANVILLE PERGAMINO",
    "1003 JUAN IGNACIO ARCE": "OPENCARS JUNIN", "1048 BRUNO VIGNALE": "OPENCARS JUNIN",
    "961 FRANCO BRAVO": "FORTECAR OLAVARRIA", "751 SANTIAGO CARRERE": "GRANVILLE SAN NICOLAS",
    "1047 GISELL LLANOS": "GRANVILLE COMODORO", "1088 FRANCO VEGA": "GRANVILLE PERGAMINO",
    "402 CRISTIAN LOPEZ": "FORTECAR JUNIN", "1080 CRISTIAN ESCALANTE": "FORTECAR NUEVE DE JULIO",
    "1021 JUAN ANDRES BRIZUELA": "GRANVILLE COMODORO", "458 OSCAR TAVANI": "GRANVILLE SAN NICOLAS",
    "781 SILVANA CHAMINE": "GRANVILLE MADRYN", "1109 JULIETA DOWNES": "FORTECAR SAN NICOLAS",
    "476 POLIZZI PABLO ANDRES": "FORTECAR PERGAMINO", "950 SOFIA DIAMELA FERNANDEZ": "GRANVILLE JUNIN",
    "1099 GASTON SENOSEAIN": "PAMPAWAGEN SANTA ROSA", "1108 FLORENCIA HAESLER": "FORTECAR SAN NICOLAS",
    "968 RODRIGO JULIAN RIOS": "GRANVILLE MADRYN", "974 CIELO QUIROGA": "FORTECAR SAN NICOLAS",
    "786 RICHARD FORMANTEL ALBORNOZ": "GRANVILLE COMODORO", "601 SOSA JUAN CARLOS": "FORTECAR CHIVILCOY",
    "1104 CELIA FABIANA GONZALEZ": "GRANVILLE CITROEN SAN NICOLAS", "1050 MANUEL SORAIZ": "FORTECAR OLAVARRIA",
    "1100 CAMPODONICO MAGALI": "FORTECAR NUEVE DE JULIO", "1112 AGUSTINA AUZA": "GRANVILLE MADRYN",
    "1111 DAMIAN PARRONDO": "GRANVILLE MADRYN", "1101 RODRIGO BACCHIARRI": "GRANVILLE TRELEW",
    "SS SANTIAGO SERVIDIA": "GRANVILLE MADRYN", "41 TOMAS DI NUCCI": "FORTECAR JUNIN",
    "414 CLAUDIO SANCHEZ": "RED SECUNDARIA", "986 RUBEN JORGE LARRIPA": "RED SECUNDARIA",
    "1031 ADRIAN FERNANDO SANCHEZ": "RED SECUNDARIA", "G GERENCIA MARC AS": "GERENCIA",
    "MARTIN POTREBICA": "FORTECAR NUEVE DE JULIO", "1116 MELINA BENITEZ": "FORTECAR NUEVE DE JULIO",
    "1119 ROMAN GAVINO": "FORTECAR NUEVE DE JULIO", "658 BRUNO GONZALEZ": "GERENCIA",
    "1118 BRENDA AGUIRRE": "FORTECAR OLAVARRIA",
    "FEDERICO RUBINO": "SUCURSAL VIRTUAL", "GERMAN CALVO": "SUCURSAL VIRTUAL",
    "JAZMIN BERAZATEGUI": "SUCURSAL VIRTUAL", "LUISANA LEDESMA": "SUCURSAL VIRTUAL",
    "CAMILA GARCIA": "SUCURSAL VIRTUAL", "CARLA VALLEJO": "SUCURSAL VIRTUAL",
    "PILAR ALCOBA": "SUCURSAL VIRTUAL", "ROCIO FERNANDEZ": "SUCURSAL VIRTUAL", 
    "1121 MARTIN EZEQUIEL POTREBICA": "FORTECAR NUEVE DE JULIO", "564 GOMEZ URIEL": "GERENCIA",
    "1128 JONATHAN LUIS PEREZ": "FORTECAR NUEVE DE JULIO", "1105 ANGEL AUGUSTO FRANCO": "GRANVILLE TRELEW",
    "1049 BRUNO VIGNALE": "OPENCARS JUNIN", "1129 MARIANO MENA": "FORTECAR TRENQUE LAUQUEN",
    "406 TOMÁS DI NUCCI": "FORTECAR JUNIN", "1119 ROMAN GAVINO": "FORTECAR NUEVE DE JULIO",
    "1131 PABLO DEMARIA": "GRANVILLE JUNIN", "1132 VALERIA NATALIA DINARDO": "GRANVILLE PERGAMINO",
    "1132 VALERIA NATALIA DINARDO": "GRANVILLE PERGAMINO", "TRINIDAD SHANAHAN": "SUCURSAL VIRTUAL", 
    "872 AGUSTIN POCHELU": "GRANVILLE TRELEW", "JULIETA CORREA": "SUCURSAL VIRTUAL", "CAMILA MARTINEZ": "SUCURSAL VIRTUAL", 
    "410 NICOLÁS FERREYRA": "FORTECAR PERGAMINO", "1113 JULIO DE LA TORRE": "GRANVILLE COMODORO", 
    "428 LOURDES BARRA SUEIRO": "GERENCIA", "837 VICTOR HUGO HERRERA": "FORTECAR TRENQUE LAUQUEN", "450 MARCOS GOMEZ": "GERENCIA",
    "1140 GONZALO MARTIN MAURO": "FORTECAR CHIVILCOY", "1144 FRANCO FIGUEROA": "FORTECAR OLAVARRIA", 
    "1143 MATIAS LEZAETA": "HUB PDA", "1141 MORENA VIDELA": "SUCURSAL VIRTUAL", "1142 MAURICIO LEIVA": "SUCURSAL VIRTUAL", 
    "LOURDES RAGGIO": "SUCURSAL VIRTUAL", "MORENA VIDELA": "SUCURSAL VIRTUAL", "MARTIN CASANOVAS": "SUCURSAL VIRTUAL",
    "1148 SAMUEL RAMBOSIO": "FORTECAR NUEVE DE JULIO", "1146 JUAN ANDRES MORALES": "GRANVILLE CITROEN SAN NICOLAS",
    "CRISTIAN LOSAURO": "SUCURSAL VIRTUAL", "1149 ALDANA GUERRA": "GRANVILLE CITROEN SAN NICOLAS",
    "1151 MAURO ALBERTO LOPEZ": "PAMPAWAGEN GENERAL PICO", "1153 SEBSTIAN ALEXIS OLIVETTI": "PAMPAWAGEN GENERAL PICO","1152 SEBASTIAN ALEXIS OLIVETTI": "PAMPAWAGEN GENERAL PICO",
    "1155 TOBIAS RODRIGUEZ": "FORTECAR SAN NICOLAS", "CANDELA BOFFI": "SUCURSAL VIRTUAL", "MAURICIO LEIVA": "SUCURSAL VIRTUAL",
    "1156 GERMAN CALVO": "OPENCARS JUNIN", "MATIAS LEZAETA": "SUCURSAL VIRTUAL", "1157 JUAN IGNACIO DIEZ": "SUCURSAL VIRTUAL", 
    "MICHELLE ANTONELLA PARDO": "SUCURSAL VIRTUAL", "1159 CARLA VALLEJO": "FORTECAR JUNIN", "1101 RODRIGO BACCHIARRI": "GRANVILLE TRELEW",
    "542 GARCIA NICOLAS": "PAMPAWAGEN SANTA ROSA", "GERARDO GONZALEZ": "SUCURSAL VIRTUAL", "1165 CLAUDIO ANDRES SULETA": "FORTECAR PERGAMINO",
    "1162 TAMARA GENOVEVA LOPEZ": "GRANVILLE CITROEN SAN NICOLAS", "1166 GERARDO ANDRES GONZALEZ": "SUCURSAL VIRTUAL",
    "1168 LAUTARO CANDAL BARCIA": "FORTECAR OLAVARRIA", "1135 GASTON SENOSEAIN": "PAMPAWAGEN SANTA ROSA",
    "1169 HERNAN ANNACARATO": "GRANVILLE PERGAMINO", "JUAN IGNACIO DIEZ": "SUCURSAL VIRTUAL",
    "1170 DOLORES GOMEZ": "FORTECAR TRENQUE LAUQUEN", "1171 DIEGO HUENELAF": "GRANVILLE TRELEW", "718 GASTON GONZALEZ": "SUCURSAL VIRTUAL",
    "1177 FERNANDO RODRIGUEZ": "GRANVILLE JUNIN", "1176 VLADIMIR PAJOVICH": "HUB PDA", "1174 JOAQUIN REINOSO": "HUB PDA", 
    "595 MONTALBANO LEANDRO": "FORTECAR CHIVILCOY", "1178 SANTINO RICASOLI": "HUB PDA", "1180 MELANY MUJICA": "HUB PDA",
    "1179 LOLA ANUNZIATA": "FORTECAR NUEVE DE JULIO", 
    "1182 NICOLAS LESCANO: "FORTECAR TRENQUE LAUQUEN",


}


if 'ventas_sucursal_memoria' not in st.session_state:
    st.session_state['ventas_sucursal_memoria'] = {}
if 'df_panel_datos' not in st.session_state:
    st.session_state['df_panel_datos'] = None

# --- FILTRO LATERAL ---
pagina = st.sidebar.radio("Seleccionar Panel:", [
    "Ranking de Asesores 🥇", 
    "Cumplimiento de Objetivos 🎯", 
    "Panel de Objetivos Sucursales"
])

# =========================================================
# OPCIÓN 1: RANKING
# =========================================================
if pagina == "Ranking de Asesores 🥇":
    st.title("🏆 Ranking de Asesores Comercial")
    c1, c2 = st.columns(2)
    with c1: u45 = st.file_uploader("Archivo U45", type=["xlsx", "xls", "csv"], key="u45_final")
    with c2: u53 = st.file_uploader("Archivo U53", type=["xlsx", "xls", "csv"], key="u53_final")
    
    if u45 and u53:
        try:
            def leer_archivo(file):
                if file.name.endswith('.csv'): return pd.read_csv(file)
                return pd.read_excel(file, engine='xlrd' if file.name.endswith('.xls') else None)
            df45_raw, df53_raw = leer_archivo(u45), leer_archivo(u53)
            c_v_45 = df45_raw.columns[4]; c_t_45 = next((c for c in df45_raw.columns if "TIPO" in str(c).upper()), "Tipo")
            c_e_45 = next((c for c in df45_raw.columns if "ESTAD" in str(c).upper()), "Estad")
            c_vo_45 = next((c for c in df45_raw.columns if "TAS. VO" in str(c).upper()), None)
            df45 = df45_raw[(df45_raw[c_e_45] != 'A') & (df45_raw[c_t_45] != 'AC')].copy()
            df45['KEY'] = df45[c_v_45].apply(limpiar_texto)
            u45_sum = df45.groupby('KEY').apply(lambda x: pd.Series({
                'VN': int((x[c_t_45].isin(['O', 'OP'])).sum()), 'VO': int((x[c_t_45].isin(['O2','O2R'])).sum()),
                'ADJ': int((x[c_t_45] == 'PL').sum()), 'VE': int((x[c_t_45] == 'VE').sum()),
                'TOMA_VO': int(x[c_vo_45].apply(lambda v: 1 if str(v).strip() not in ['0', '0.0', 'nan', 'None', '', '0,0'] else 0).sum()) if c_vo_45 else 0
            })).reset_index()
            c_v_53 = df53_raw.columns[0]; df53 = df53_raw.copy(); df53['KEY'] = df53[c_v_53].apply(limpiar_texto)
            u53_sum = df53.groupby('KEY').size().reset_index(name='PDA')
            ranking_base = pd.merge(u45_sum, u53_sum, on='KEY', how='outer').fillna(0)
            maestro_limpio = {limpiar_texto(k): v for k, v in maestro_asesores.items()}
            ranking_base['Sucursal'] = ranking_base['KEY'].map(maestro_limpio)
            ranking_base = ranking_base.dropna(subset=['Sucursal']).copy()
            for c in ['VN', 'VO', 'PDA', 'ADJ', 'VE', 'TOMA_VO']: ranking_base[c] = ranking_base[c].astype(int)
            ranking_base['TOTAL'] = ranking_base['VN'] + ranking_base['VO'] + ranking_base['ADJ'] + ranking_base['VE'] + ranking_base['PDA']
            st.session_state['ventas_sucursal_memoria'] = ranking_base.groupby('Sucursal')['TOTAL'].sum().to_dict()
            def asignar_prioridad(suc):
                if suc == "GERENCIA": return 2
                if suc == "RED SECUNDARIA": return 1
                return 0
            ranking_base['Prioridad'] = ranking_base['Sucursal'].apply(asignar_prioridad)
            ranking_base = ranking_base.sort_values(by=['Prioridad', 'TOTAL', 'TOMA_VO'], ascending=[True, False, False]).reset_index(drop=True)
            col_f1, col_f2 = st.columns(2)
            with col_f1: filtro_sucursal = st.multiselect("Filtrar por Sucursal:", sorted(ranking_base['Sucursal'].unique()))
            with col_f2: filtro_asesor = st.text_input("Buscar Asesor:")
            ranking = ranking_base.copy()
            if filtro_sucursal: ranking = ranking[ranking['Sucursal'].isin(filtro_sucursal)]
            if filtro_asesor: ranking = ranking[ranking['KEY'].str.contains(filtro_asesor.upper())]
            if not filtro_sucursal and not filtro_asesor:
                st.write("## 🎖️ Cuadro de Honor")
                podio_cols = st.columns(3); meds, cols_p = ["🥇", "🥈", "🥉"], ["#FFD700", "#C0C0C0", "#CD7F32"]
                for i in range(min(3, len(ranking))):
                    asesor = ranking.iloc[i]
                    with podio_cols[i]:
                        st.markdown(f'<div style="text-align: center; border: 2px solid {cols_p[i]}; border-radius: 15px; padding: 15px; background-color: #f9f9f9;"><h1 style="margin: 0;">{meds[i]}</h1><p style="font-weight: bold; margin: 5px 0;">{asesor["KEY"]}</p><h2 style="color: #1f77b4; margin: 0;">{asesor["TOTAL"]} <small>u.</small></h2><span style="font-size: 0.8em; color: gray;">{asesor["Sucursal"]}</span></div>', unsafe_allow_html=True)
                st.divider()
            ranks = [f"🥇 1°" if i==0 else f"🥈 2°" if i==1 else f"🥉 3°" if i==2 else f"{i+1}°" for i in range(len(ranking))]
            ranking['Rank'] = ranks
            final_display = ranking[['Rank', 'KEY', 'VN', 'VO', 'PDA', 'ADJ', 'VE', 'TOTAL', 'TOMA_VO', 'Sucursal']].rename(columns={'KEY': 'Asesor'})
            def color_y_centrado(row):
                styles = ['text-align: center'] * len(row)
                if row['Sucursal'] == "SUCURSAL VIRTUAL": styles = [s + '; color: #1a73e8' for s in styles]
                elif row['Sucursal'] == "RED SECUNDARIA": styles = [s + '; color: #8e44ad' for s in styles]
                elif row['Sucursal'] == "GERENCIA": styles = [s + '; color: #e67e22' for s in styles]
                return styles
            st.dataframe(final_display.style.apply(color_y_centrado, axis=1), use_container_width=True, hide_index=True)
            df_v = ranking[ranking['Sucursal'] != "SUCURSAL VIRTUAL"]
            totales = pd.DataFrame({'Rank': ['-'], 'Asesor': ['TOTAL'], 'VN': [df_v['VN'].sum()], 'VO': [df_v['VO'].sum()], 'PDA': [df_v['PDA'].sum()], 'ADJ': [df_v['ADJ'].sum()], 'VE': [df_v['VE'].sum()], 'TOTAL': [df_v['TOTAL'].sum()], 'TOMA_VO': [df_v['TOMA_VO'].sum()], 'Sucursal': ['-']})
            st.table(totales.set_index('Asesor').style.set_properties(**{'text-align': 'center'}))
            df_csv = pd.concat([final_display, totales]).fillna("")
            st.download_button(label="📥 Descargar Ranking CSV", data=df_csv.to_csv(index=False, encoding='utf-8-sig').encode('utf-8-sig'), file_name='ranking_comercial.csv', mime='text/csv')
        except Exception as e: st.error(f"Error: {e}")

# =========================================================
# OPCIÓN 2: CUMPLIMIENTO
# =========================================================
elif pagina == "Cumplimiento de Objetivos 🎯":
    st.title("🎯 Cumplimiento de Objetivos")
    ventas_reales = st.session_state.get('ventas_sucursal_memoria', {})
    if not ventas_reales:
        st.warning("⚠️ Sube primero los archivos en el panel de Ranking para ver datos aquí.")
    f_meta = st.file_uploader("Sube el archivo 'cumplimiento de objetivos.xlsx'", type=["xlsx"])
    if f_meta:
        try:
            df_m = pd.read_excel(f_meta)
            df_m.columns = [str(c).strip() for c in df_m.columns]
            cols = df_m.columns
            df_m[cols[3]] = 0 
            for idx, row in df_m.iterrows():
                suc_excel = limpiar_texto(row[cols[0]])
                if "TOTAL" in suc_excel: continue
                for s_mem, val in ventas_reales.items():
                    s_mem_limpia = limpiar_texto(s_mem)
                    if s_mem_limpia in suc_excel or suc_excel in s_mem_limpia:
                        df_m.at[idx, cols[3]] = val
            marcas = ["OPENCARS", "PAMPAWAGEN", "GRANVILLE", "FORTECAR"]
            inicio = 0
            for idx, row in df_m.iterrows():
                nombre_fila = str(row[cols[0]]).upper()
                if "TOTAL" in nombre_fila and any(m in nombre_fila for m in marcas):
                    df_m.at[idx, cols[3]] = df_m.iloc[inicio:idx, 3].sum()
                    inicio = idx + 1
            idx_total_general = df_m[df_m[cols[0]].str.contains("TOTAL GENERAL", na=False, case=False)].index
            if not idx_total_general.empty:
                suma_marcas = df_m[(df_m[cols[0]].str.contains("TOTAL", case=False)) & (df_m[cols[0]].str.contains("|".join(marcas), case=False))][cols[3]].sum()
                suma_red = df_m[(df_m[cols[0]].str.contains("RED SECUNDARIA", case=False)) & (~df_m[cols[0]].str.contains("TOTAL GENERAL", case=False))][cols[3]].sum()
                df_m.at[idx_total_general[0], cols[3]] = suma_marcas + suma_red
            df_m[cols[1]] = pd.to_numeric(df_m[cols[1]], errors='coerce').fillna(0).astype(int)
            df_m[cols[2]] = pd.to_numeric(df_m[cols[2]], errors='coerce').fillna(0).astype(int)
            df_m[cols[3]] = df_m[cols[3]].astype(int)
            col_pct_n1, col_pct_n2 = "% N1", "% N2"
            df_m[col_pct_n1] = (df_m[cols[3]] / df_m[cols[1]]).replace([float('inf'), -float('inf')], 0).fillna(0)
            df_m[col_pct_n2] = (df_m[cols[3]] / df_m[cols[2]]).replace([float('inf'), -float('inf')], 0).fillna(0)
            df_m["Faltante N1"] = (df_m[cols[1]] - df_m[cols[3]]).apply(lambda x: x if x > 0 else 0)
            df_m["Faltante N2"] = (df_m[cols[2]] - df_m[cols[3]]).apply(lambda x: x if x > 0 else 0)
            st.session_state['df_panel_datos'] = df_m.copy()
            def resaltar_totales(row):
                if "TOTAL" in str(row[cols[0]]).upper(): return ['font-weight: bold; background-color: #f0f2f6'] * len(row)
                return [''] * len(row)
            def semaforo_fuente(val):
                if val >= 1.0: color = '#28a745'
                elif val >= 0.8: color = '#fd7e14'
                else: color = '#dc3545'
                return f'color: {color}; font-weight: bold; text-align: center'
            st.write("### ✅ Resumen de Cumplimiento")
            df_final = df_m[[cols[0], cols[1], cols[2], cols[3], col_pct_n1, col_pct_n2, "Faltante N1", "Faltante N2"]]
            estilo_df = df_final.style.apply(resaltar_totales, axis=1).map(semaforo_fuente, subset=[col_pct_n1, col_pct_n2]).format({cols[1]: "{:,.0f}", cols[2]: "{:,.0f}", cols[3]: "{:,.0f}", col_pct_n1: "{:.1%}", col_pct_n2: "{:.1%}", "Faltante N1": "{:,.0f}", "Faltante N2": "{:,.0f}"})
            st.dataframe(estilo_df, use_container_width=True, hide_index=True, height=(len(df_final) + 1) * 36)
        except Exception as e: st.error(f"Error: {e}")

# =========================================================
# OPCIÓN 3: PANEL DE OBJETIVOS SUCURSALES (AJUSTADO)
# =========================================================
elif pagina == "Panel de Objetivos Sucursales":
    st.title("📊 Panel de Control de Objetivos Sucursales")
    if st.session_state['df_panel_datos'] is None:
        st.warning("⚠️ Sin datos. Por favor, procesa primero el Panel 'Cumplimiento de Objetivos 🎯'.")
    else:
        df_m = st.session_state['df_panel_datos']
        cols = df_m.columns
        fila_total = df_m[df_m[cols[0]].str.contains("TOTAL GENERAL", case=False, na=False)].iloc[0]
        
        c1, c2, c3, c4, c5 = st.columns(5)
        c1.metric("Logrado Total", f"{int(fila_total[cols[3]])}")
        c2.metric("Objetivo N1", f"{int(fila_total[cols[1]])}")
        c3.metric("Objetivo N2", f"{int(fila_total[cols[2]])}")
        
        # AJUSTE: % en número entero sin decimales
        c4.metric("% Cumpl. N1", f"{fila_total['% N1']:.0%}")
        c5.metric("% Cumpl. N2", f"{fila_total['% N2']:.0%}")
        
        st.divider()

        # 1. RENDIMIENTO POR SUCURSAL (NÚMEROS MÁS GRANDES)
        st.subheader("Rendimiento por Sucursal")
        df_suc = df_m[~df_m[cols[0]].str.contains("TOTAL", case=False, na=False)].copy()
        fig_barras = px.bar(df_suc, x=cols[0], y=[cols[3], cols[1], cols[2]], barmode='group', text_auto=True, labels={'value': 'Unidades', 'variable': 'Hito'}, color_discrete_map={cols[3]: '#00CC96', cols[1]: '#636EFA', cols[2]: '#AB63FA'})
        fig_barras.update_traces(textfont_size=14, textposition="outside")
        st.plotly_chart(fig_barras, use_container_width=True)

        # 2. RANKING Y TERMÓMETRO
        col_l, col_r = st.columns([2, 1])
        with col_l:
            st.subheader("Cumplimiento por Marca (N1)")
            df_marcas = df_m[df_m[cols[0]].str.contains("TOTAL", case=False) & ~df_m[cols[0]].str.contains("GENERAL", case=False)].copy()
            df_marcas = df_marcas.sort_values("% N1", ascending=True)
            fig_m = px.bar(df_marcas, x="% N1", y=cols[0], orientation='h', text_auto='.0%', color="% N1", color_continuous_scale='RdYlGn')
            st.plotly_chart(fig_m, use_container_width=True)
        with col_r:
            st.subheader("Avance Global")
            fig_g = go.Figure(go.Indicator(mode="gauge+number", value=fila_total["% N1"]*100, number={'suffix': "%", 'valueformat': '.0f'}, gauge={'axis': {'range': [0, 110]}, 'bar': {'color': "black"}, 'steps': [{'range': [0, 80], 'color': "#ff4b4b"}, {'range': [80, 90], 'color': "#ffa500"}, {'range': [90, 110], 'color': "#00CC96"}]}))
            st.plotly_chart(fig_g, use_container_width=True)

        # 3. MATRIZ DE SEGUIMIENTO (ORDENADA POR %)
        st.subheader("Matriz de Seguimiento (Ordenada por %)")
        m1, m2 = st.columns(2)
        with m1:
            st.success("🟢 Líderes (>= 90% N1)")
            df_lideres = df_suc[df_suc["% N1"] >= 0.9][[cols[0], "% N1", "Faltante N1"]].sort_values("% N1", ascending=False)
            st.dataframe(df_lideres.style.format({"% N1": "{:.0%}"}), hide_index=True, use_container_width=True)
        with m2:
            st.error("🔴 Alerta (< 90% N1)")
            df_alerta = df_suc[df_suc["% N1"] < 0.9][[cols[0], "% N1", "Faltante N1"]].sort_values("% N1", ascending=False)
            st.dataframe(df_alerta.style.format({"% N1": "{:.0%}"}), hide_index=True, use_container_width=True)

        # 4. GRÁFICO SEMÁFORO
        st.subheader("🚦 Semáforo de Cumplimiento")
        df_sem = df_suc.sort_values("% N1", ascending=False)
        fig_sem = px.bar(df_sem, x=cols[0], y="% N1", color="% N1", text_auto=".0%", color_continuous_scale=['#dc3545', '#fd7e14', '#28a745'], range_color=[0, 1])
        fig_sem.add_hline(y=0.9, line_dash="dash", line_color="white", annotation_text="Meta 90%")
        st.plotly_chart(fig_sem, use_container_width=True)
