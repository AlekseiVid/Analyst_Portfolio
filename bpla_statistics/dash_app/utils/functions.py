import dash_bootstrap_components as dbc
from dash import html
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import plotly as plt

def create_card(title, card_id, icon_class,value):
    return dbc.Card(
        dbc.CardBody(
            [
                html.Div(
                    [
                        html.I(
                            className=f"fas {icon_class} card-icon",
                        ),
                        html.H4(title, className="card-title"),
                    ],
                    className="d-flex align-items-center",
                ),
                html.H5(value,id=card_id),
            ],
            className="card-body",
        ),
        className="card",
    )


def fig_dynamics(df, param, year):
    fig = go.Figure()
    if param == 'p_2':
        if year == 'All':
            df.iloc[:,0:-3] =(100*df.iloc[:,0:-3].div(df[('All','sum')],axis=0)).round(2)
            df = df.iloc[:,0:-3]
        else:
            df.iloc[:,0:-1] =(100*df.iloc[:,0:-1].div(df['sum'], axis=0)).round(2)
            df = df.iloc[:,0:-1]
    else:
        if year == 'All':  
            df = df.iloc[:,0:-3]
        else:   
            df = df.iloc[:,0:-1]       
    if year == 'All':
        x = df.columns.tolist()
        x = [f'{y%2000}.{m}' for y, m in x]
    else:
        x = df.columns.tolist()
        x = [f'{year%2000}.{m}' for m in x]
    df = df.rename(index={'All':'Вся страна'})
    for t,i in df.iterrows():  
        y=i.values
        fig.add_trace(
                    go.Scatter(
                            x=x, 
                            y=y, 
                            mode='lines+markers',  
                            name=t
                        )
            )
    fig.update_layout(
                    legend_orientation="h",
                    legend=dict(x=.5,y = 1.2, xanchor="center"),
                    margin=dict(l=0, r=0, t=0, b=0),
                    
        )
    fig.update_layout(
                    width=1150,
                    height=600,
                    bargap=0.1,
                    xaxis_title="Месяцы",
                    yaxis_title="Количество полетов",
                    paper_bgcolor='#e5ecf6',
        )
    return fig


def fig_top_10(df_top,param_2):
    df_top = df_top.sort_values()
    fig_top = go.Figure()
    if param_2 == 'p_1': title_x = r'Кол-во полетов'
    if param_2 == 'p_2': title_x = r'Кол-во/площадь, 1/тыс.кв.км'
    if param_2 == 'p_3': title_x = r'Кол-во/население, 1/тыс.чел'
    if param_2 == 'p_4': title_x = r'Кол-во/плот.насел, 1/чел/кв.км'     
    fig_top.add_trace(
                    go.Bar(    
                        y=df_top.index, 
                        x=df_top.values,
                        orientation='h',     
                    )
            )
    fig_top.update_layout(
                        showlegend=False,
                        width=1150,
                        height=600,
                        bargap=0.1,
                        margin=dict(l=0, r=5, t=0, b=0),
                        paper_bgcolor='#e5ecf6',
                        yaxis_title=None,
                        xaxis_title_text=title_x,
                        xaxis_tickfont_size=14,
                        yaxis_tickfont_size=16,
                        xaxis_title_font_size=16 
            )
    return fig_top

def fig_heatmap(df_filt,russia_map,year_1,month):
    color = plt.colors.sample_colorscale('Viridis', 201, low=0.5, high=1, colortype='rgb')
    n = 0
    value_max = df_filt.max()
    for i, r in df_filt[df_filt == 0].items():
        count_text = f"Количество полетов:<b>0 </b>"
        text = f'<b>{i}</b><br>{count_text}'
        russia_map.update_traces(
                                selector=dict(name=i), 
                                text=text,
                                fillcolor='lightblue',

                    )
    for i, r in df_filt[df_filt != 0].items():
        n = int((200/value_max)*r)
        count_text = f"Количество полетов: <b>{r:_} </b>".replace('_', ' ')
        text = f'<b>{i}</b><br>{count_text}'
        russia_map.update_traces(
                                selector=dict(name=i),
                                text=text,
                                fillcolor=color[n]
                    )    
    russia_map.update_traces(
                            selector = dict(name='scale'),  
                            marker = dict(  
                                        size=1,
                                        cmax=value_max,
                                        cmin=1,
                                        colorbar=dict(title=dict(text="Кол-во полетов")),
                                        colorscale=color
                                    )                                     
                )   
    return russia_map

def fig_duration(duration,year_1,month):
    mean_d = duration.values.mean()
    duration.name = 'Кол-во полетов'
    fig_dur = px.histogram(duration, labels={'value': 'Длительность полета, часы'},nbins=25)
    fig_dur.add_vline(
                    x=mean_d, 
                    line_width=3, 
                    line_dash="dash", 
                    line_color="red",              
                    annotation_text=f"Среднее значение: {mean_d:.2f}"
            ) 
    fig_dur.update_layout(
                        showlegend=False,
                        autosize=False,
                        width=475,
                        height=300,
                        bargap=0.1,
                        margin=dict(l=0, r=5, t=0, b=0),
                        paper_bgcolor='#e5ecf6',
                        yaxis=dict(
                                title=dict(
                                             text="Кол-во полетов",
                                        )
                                )          
            )
    return fig_dur

def fig_hour(hour_dist,year_1,month):
    hour = hour_dist.value_counts().sort_index()
    fig_h = px.bar(
                x=hour.index, 
                y = hour.values, 
                labels={'x':'Час', 'y':'Число полетов'}
            )
    fig_h.update_layout(
                    showlegend=False,
                    autosize=False,
                    width=450,
                    height=300,
                    bargap=0.1,
                    margin=dict(l=0, r=5, t=0, b=0),
                    paper_bgcolor='#e5ecf6'                                    
            )
    return fig_h

def general_info(df):
    num_record = str(len(df))
    max_y = df['year'].max()
    max_m = df['month'].max()
    min_y = df['year'].min()
    min_m = df['month'].min()
    date = f'с {min_y}.{min_m}\n по {max_y}.{max_m}'
    lid_reg = str(df['def_region'].value_counts().index[0])
    return num_record,date,lid_reg

def dynamics_table(df):
    year = df['year'].unique()
    df_month_table = df.groupby(['def_region', 'month','year'],
                                observed=False)['month'].count().unstack().unstack()
    df_month_table[('All','sum')] = df_month_table.sum(axis=1)
    for i in year:
        df_month_table[(i,'sum')] = df_month_table[i].sum(axis=1)
    df_month_table.loc['All'] = df_month_table.sum(axis=0)
    df_month_table = df_month_table.sort_values(by=('All','sum'), ascending=False)
    return df_month_table