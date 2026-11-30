"""Presentation helpers; no forecast calculations or storage changes."""
from html import escape
import streamlit as st

def cards(items):
    body=''.join(f'<div class="ovui-card"><div class="ovui-label">{escape(str(k))}</div><div class="ovui-value">{escape(str(v))}</div></div>' for k,v in items)
    st.markdown('<style>.ovui-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:14px;margin:12px 0}.ovui-card{background:#17365d!important;border:1px solid #41699b;border-top:4px solid #5b91ff;border-radius:16px;padding:20px;min-width:0}.ovui-card .ovui-label{color:#dceaff!important;-webkit-text-fill-color:#dceaff!important;font-size:.95rem}.ovui-card .ovui-value{color:#fff!important;-webkit-text-fill-color:#fff!important;font-size:clamp(1.3rem,2.3vw,2rem);font-weight:800;overflow-wrap:anywhere;margin-top:12px}</style><div class="ovui-grid">'+body+'</div>',unsafe_allow_html=True)

def panel(title, message, tone='blue'):
    accent={'blue':'#8ee8de','normal':'#86efac','warning':'#fcd34d','critical':'#fda4af'}.get(tone,'#8ee8de')
    st.markdown(f'<div style="background:#102b50!important;border-left:5px solid {accent};border-radius:14px;padding:20px;margin:12px 0"><div style="color:{accent}!important;-webkit-text-fill-color:{accent}!important;font-size:1.2rem;font-weight:800">{escape(str(title))}</div><div style="color:#fff!important;-webkit-text-fill-color:#fff!important;line-height:1.6;margin-top:10px">{escape(str(message))}</div></div>',unsafe_allow_html=True)

def table(frame, height=420):
    headers=''.join(f'<th>{escape(str(c))}</th>' for c in frame.columns)
    rows=[]
    for row in frame.itertuples(index=False,name=None):
        cells=[]
        for col,val in zip(frame.columns,row):
            text=str(val)
            if col=='Capacity Status':
                text,fg,bg={'Breach':('Critical','#991b1b','#fee2e2'),'Warning':('Warning','#854d0e','#fef3c7'),'Within warning threshold':('Normal','#166534','#dcfce7')}.get(text,(text,'#17365d','#e2e8f0'))
                cells.append(f'<td><span style="background:{bg};color:{fg}!important;-webkit-text-fill-color:{fg}!important;border-radius:8px;padding:4px 9px;font-weight:700">{escape(text)}</span></td>')
            else:
                cells.append(f'<td>{escape(text)}</td>')
        rows.append('<tr>'+''.join(cells)+'</tr>')
    st.markdown(f'<style>.ovui-table{{overflow:auto;max-height:{int(height)}px;border:1px solid #cbdcf0;border-radius:14px;margin:10px 0 18px}}.ovui-table table{{width:100%;border-collapse:separate;border-spacing:0;font-size:.94rem}}.ovui-table th{{position:sticky;top:0;background:#17365d!important;color:#fff!important;-webkit-text-fill-color:#fff!important;z-index:1;text-align:left;padding:13px}}.ovui-table td{{color:#17365d!important;-webkit-text-fill-color:#17365d!important;padding:11px 13px;border-bottom:1px solid #dbe5f0;background:#fff}}.ovui-table tr:nth-child(even) td{{background:#f0f5fc}}</style><div class="ovui-table"><table><thead><tr>{headers}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>',unsafe_allow_html=True)
