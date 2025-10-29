import pandas as pd
import numpy as np
import geopandas as gpd
import dash
from dash import Dash,html,dash_table
from dash import dcc
from dash import html
from dash.dependencies import Input, Output
import dash_bootstrap_components as dbc
from utils.functions import create_card,fig_dynamics,fig_top_10,general_info
from utils.functions import fig_heatmap,fig_duration, fig_hour,dynamics_table
from utils.map_figure import mapFigure

df = pd.read_csv(r'data\data.csv')
reg = pd.read_csv(r'data\region.csv')
name_month = ['янв.', 'февр.','март' ,'апр.','май', 'июнь', 'июль', 'авг.', 'сент.', 'окт.', 'нояб.', 'дек.']
column_top10 = ['Регион','Кол-во\n полетов','Процент, %','Кол-во/\nплот.нас']
russia_map = mapFigure()
num_record,date,lid_reg = general_info(df)
df_month_table = dynamics_table(df)

app = Dash(
        __name__,
        use_pages=False,
        title="Статистика полетов",
        external_stylesheets=[dbc.themes.BOOTSTRAP],
)

app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        {%css%}
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">  
    </head>
    <body>
        {%app_entry%}
        {%config%}
        {%scripts%}
        {%renderer%}
    </body>
</html>
"""

top_side =  dbc.Row(
                [
                    dbc.Col(
                        [
                        html.Img(
                                src = r"assets/logos/logo.png",
                                style={
                                    'height':'60px', 
                                    'width':'120px', 
                                    'margin-right': '0px',                                    
                                    'margin-left': '0px', 'float': 'left'
                                }
                            ),                           
                        ],
                        width=1
    
                    ),   
                    dbc.Col(
                        [
                            html.H3(
                                "Лидеры цифровой трансформации 2025",
                                className="title-topsade"
                            )
                           
                        ],
                        style={
                            'display': 'flex',         
                            'align-items': 'center',    
                            'justify-content': 'left'
                        },
                        width=8
                    ),                                                                 
                ],
                className="top-card"
            )

app_title = html.Div(
                [
                    html.Br(),
                    
                    html.H2(
                        "Статистика полетов БПЛА", 
                        className="title",
                    ),
                ]
            )

general_inf = dbc.Row(
                    [
                        html.Br(),
                        dbc.Col(
                            create_card('Всего полетов', "numfly-card", "fa-list", num_record),
                            width=4,
                        ),
                        dbc.Col(
                            create_card("Доступный период", "date-card", "fa-database",date),
                            width=4,
                        ),
                        dbc.Col(
                            create_card("Регион лидер", "top-card", "fa-star", lid_reg),
                            width=4,
                        ),
                    ],
                    className='content-body'
                )

heat_map =  html.Div(
                [
                    html.Br(),
                    html.H3(
                        "Тепловая карта полетов по регионам", 
                        className="title",
                    ),

                    dbc.Row(
                        [
                            dbc.Col(
                                [
                                    html.H3(
                                        "Год:",
                                        className="title-parametr",
                                    ),
                                    dcc.Dropdown(
                                            id="year-dropdown",
                                            options=[
                                                     {"label": "Весь период", "value": "All"}
                                                    ]
                                                    +   [
                                                        {"label": col, "value": col}
                                                        for col in [2025,2024]
                                                        ],
                                            value="All",
                                            clearable=True,
                                            multi=False,
                                            placeholder="Select here",
                                            className="my-custom-dropdown",
                                    ),                               
                                ],
                                width=2,
                                className='slider-body'
                            ),
                            dbc.Col(
                                [
                                    html.H3(
                                            "Месяц:",
                                            className="title-parametr",
                                    ),
                                    dcc.RangeSlider(  
                                                id = 'slider-month',
                                                value=[1,12],
                                                step = 1,                                              
                                                min=1,
                                                max=12,
                                                disabled = True,
                                                allowCross=False,
                                                marks={
                                                    i: {
                                                    "label": name_month[i-1],
                                                    "style": { 
                                                            "white-space": "nowrap",
                                                            'color':"#fcfcfc",
                                                            'font-size': '15px'
                                                        },
                                                    }
                                                    for i in range(1, 13)
                                                },                     
                                    )
                                ],
                                width=6,
                                className='slider-body'
                            )
                        ],
                        className='content-body'
                    ),
                    dbc.Row(
                        [
                            dcc.Loading(
                                dcc.Graph(                                   
                                    id="heart-map",
                                    style={"height": "550px"},
                                ),
                                type="circle",
                                color="#830bbb",
                            ),
                        ],
                        className='map-body'
                    )               
                ],         
            )

graf_line_2 =   html.Div(
                    [
                        html.H3(
                            "Основные показатели за выбранный период",
                            className="subtitle-small",
                        ),
                        dbc.Row( 
                            [
                                dbc.Col(
                                    [
                                        html.H3(
                                            "Распределение по длительности полета",
                                            className="subtitle-small",
                                        ),
                                        html.Br(),
                                        dcc.Loading(
                                            dcc.Graph(
                                                id="time-chart",
                                                config={"displayModeBar": False},
                                                style={"height": "290px",'width':'475px'},
                                            ),
                                            type="circle",
                                            color="#4bbdff",
                                        )
                                    ],
                                    width=4,
                                    className="card"
                                ),
                                dbc.Col(
                                    [ 
                                        html.H3(
                                                "Пиковая нагрузка",
                                                className="subtitle-small",
                                            ),
                                            html.Br(),
                                            dcc.Loading(
                                                dcc.Graph(
                                                    id="pic-chart",
                                                    config={"displayModeBar": False},
                                                    style={"height": "290px",'width':'450px'},
                                                ),
                                                type="circle",
                                                color="#4bbdff",
                                                )
                                    ],
                                    width="auto",
                                    className="card"
                                ),
                                dbc.Col(
                                    [
                                        html.H3(
                                            "Показатели Топ-10 регионов",
                                            className="subtitle-small",
                                        ),
                                        html.Br(),
                                        dcc.Loading(
                                            dash_table.DataTable(
                                                                id="top10-chart",
                                                                columns=[{'id':i,'name':i} for i in column_top10],
                                                                page_action='none',
                                                                style_table=
                                                                        {
                                                                        "height": "300px",
                                                                        'width':'450px',
                                                                        'overflowY': 'auto',
                                                                        'overflowX': 'auto'
                                                                        },
                                                                fixed_rows={'headers': True},
                                                                style_cell=
                                                                        {
                                                                        'minWidth': 110, 
                                                                        'maxWidth': 200, 
                                                                        'width': 85,
                                                                        'textAlign': 'left',
                                                                        'backgroundColor': '#e5ecf6'
                                                                        },
                                                                style_header=
                                                                        {                                                
                                                                        'whiteSpace': 'normal', 
                                                                        'height': 'auto',      
                                                                        }
                                            ),
                                            type="circle",
                                            color="#4bbdff",
                                        ),
                                        html.Br()
                                    ],
                                    width="auto",
                                    className="card"
                                ),
                            ],                  
                        ),               
                    ],
                    className='content-body'
                )

graf_line_3 =   html.Div(
                    [
                        html.Br(),
                        html.H3(
                            "Топ-10 регионов", 
                            className="title",
                        ),
                        html.Br(),
                        dbc.Row(
                            [
                                dbc.Col(
                                    [
                                        dcc.Loading(
                                            dcc.Graph(
                                                    id="top10_reg-chart",
                                                    config={"displayModeBar": False},
                                                    style={"height": "600px"},
                                            ),
                                            type="circle",
                                            color="#4bbdff",
                                        )
                                    ],
                                    width=10,
                                ),
                                dbc.Col(
                                    [
                                        html.H3(
                                            "Год:",
                                            className="title-parametr",
                                        ),
                                        dcc.Dropdown(
                                                    id="year_2-dropdown",
                                                    options=[
                                                            {"label": "Весь период", "value": "All"}
                                                            ]
                                                            + [
                                                              {"label": col, "value": col}
                                                              for col in [2025,2024]
                                                              ],
                                                    value="All",
                                                    clearable=True,
                                                    multi=False,
                                                    placeholder="Select here",
                                                    className="custom-dropdown",
                                        ),
                                        html.H3(
                                            "Показатель:",
                                            className="title-parametr",
                                        ),
                                        dcc.Dropdown(
                                                id="param_2-dropdown",
                                                options=[
                                                        {"label": "Кол-во полетов", "value": "p_1"},
                                                        {"label": "Кол-во/площадь", "value": "p_2"},
                                                        {"label": "Кол-во/население", "value": "p_3"},
                                                        {"label": "Кол-во/плотн.населения", "value": "p_4"}                                                 
                                                        ],                                            
                                                value="p_1",
                                                clearable=True,
                                                multi=False,
                                                placeholder="Select here",
                                                className="custom-dropdown",
                                        ),                       
                                    ],                        
                                    width=2,
                                ),
                            ],
                            className="chart-card"
                        ),  
                    ],                   
                )

graf_line_4 =   html.Div(
                    [
                        html.Br(),
                        html.H3(
                            "Динамика изменения числа полетов",  # title
                            className="title",
                        ),                          
                        html.Br(),
                        dbc.Row(
                            [
                                dbc.Col(
                                    dcc.Loading(
                                        dcc.Graph(
                                                id="dinamic-chart",
                                                config={"displayModeBar": False},
                                                style={"height": "600px"},
                                        ),
                                        type="circle",
                                        color="#4bbdff",
                                    ),
                                    width=10,
                                ),
                                dbc.Col(
                                    [
                                        html.H3(
                                            "Год:",
                                            className="title-parametr",
                                        ),
                                        dcc.Dropdown(
                                                id="year_3-dropdown",
                                                options=[
                                                        {"label": "Весь период", "value": "All"}
                                                        ]
                                                        + [
                                                          {"label": col, "value": col}
                                                          for col in [2025,2024] 
                                                          ],
                                                value="All",
                                                clearable=True,
                                                multi=False,
                                                placeholder="Select here",
                                                className="custom-dropdown",
                                        ),
                                        html.H3(
                                            "Параметр:",
                                            className="title-parametr",
                                        ),
                                        dcc.Dropdown(
                                                id="param_3-dropdown",
                                                options=[
                                                        {"label": "Кол-во полетов", "value": "p_1"},
                                                        {"label": "В процентах", "value": "p_2"},            
                                                        ],
                                                value="p_2",
                                                clearable=True,
                                                multi=False,
                                                placeholder="Select here",
                                                className="custom-dropdown",
                                        ),
                                        html.H3(
                                            "Регионы:",
                                            className="title-parametr",
                                        ),
                                        dcc.Dropdown(
                                                id="region-dropdown",
                                                options=[
                                                        {"label": "Топ-5 ", "value": "top"},
                                                        {"label": "Вся страна", "value": "All"},            
                                                        ]+
                                                        [ 
                                                        {"label": i, "value": i}
                                                        for i in reg['region'].sort_values(ascending=True).values
                                                        ],      
                                                value="top",
                                                clearable=True,
                                                multi=True,
                                                placeholder="Select here",
                                                className="custom-dropdown",
                                        ),
                                    ],                                                               
                                    width=2,
                                ),
                            ],
                            className="chart-card"
                        ),  
                    ],    
                )

app.layout =    html.Div(
                    [
                        top_side,
                        app_title,
                        general_inf,
                        heat_map,
                        graf_line_2,
                        graf_line_3,
                        graf_line_4          
                    ],
                    className="body"
                )

@app.callback(
    [
    Output('heart-map', 'figure'), 
    Output('time-chart', 'figure'),
    Output('pic-chart', 'figure'),
    Output("top10-chart", 'data'),
    Output('slider-month', 'disabled'),
    Output('slider-month', 'max'),
    Output('slider-month', 'value'),  
    ],
    [
    Input('year-dropdown', 'value'),
    Input('slider-month', 'value'),
    ],
)
def heat_map(year_1,month):
    region_zero = pd.Series(index=reg.region, data = {'count':[0]*len(reg)}) 
    m_in_year = []
    max_month_slider = 12
    if year_1 == 'All':
        df_filt = df_month_table['All']['sum'].copy()
        df_filt = df_filt.drop('All', axis = 0)
        disabled = True
        max_month = 12
    else:
        disabled = False
        df_filt =df_month_table[year_1].copy()
        df_filt = df_filt.drop('All', axis = 0)
        m_in_year =df_filt.columns[df_filt.isnull().all()].tolist()
        if m_in_year:
            max_month = min([min(m_in_year)-1,month[1]])
            max_month_slider = min(m_in_year)-1
            if month[0] > max_month:
                min_month = 1
            else:
                min_month =  month[0]
        else:
            min_month = month[0]
            max_month = month[1]   
        df_filt = df_filt.loc[:,min_month:max_month]
        df_filt = df_filt.sum(axis=1)
        df_filt.name = 'count'
        region_zero.update(df_filt)
        df_filt=region_zero
    map = fig_heatmap(df_filt,russia_map,year_1,month )
    if year_1 =='All':
        duration = df.loc[(df['duration'] <= 25)&(df['duration'] > 0),['duration']]
        hour_dist = df['hour']
    else:
        duration = df.loc[(df['duration'] <= 25)&(df['duration'] > 0)&(df['year'] ==year_1 )]
        duration = duration.loc[(duration['month'] >= min_month)&(duration['month'] <= min_month), ['duration'] ]
        hour_dist = df.loc[(df['year'] == year_1 )&(df['month'] >= min_month)&(df['month'] <= min_month)]['hour']
    fig_dur = fig_duration(duration,year_1,month)
    fig_h = fig_hour(hour_dist,year_1,month)
    if len(df_filt) >= 10:
        df_table = df_filt.sort_values( ascending=False).iloc[0:10].copy()    
    else:
        df_table = df_filt.sort_values( ascending=False).copy()  
    df_table.name = 'sum'
    df_table = pd.merge(df_table, reg[['region','population','area']], how='left',
                        left_index=True,  right_on ='region' )
    df_table['Кол-во/\nплот.нас'] = df_table['sum']/(df_table['population']/df_table['area'])
    df_table['Кол-во/\nплот.нас'] = df_table['Кол-во/\nплот.нас'].astype(float).round(2)
    df_table['Процент, %'] = 100*df_table['sum']/df_filt.sum()
    df_table['Процент, %'] = df_table['Процент, %'].astype(float).round(2)
    df_table = df_table.rename(columns={'region':'Регион','sum':'Кол-во\n полетов'}) 
    df_table = df_table[column_top10]
    data = df_table.to_dict('records')
    return [map,fig_dur,fig_h,data,disabled,max_month_slider,[month[0],max_month]]

@app.callback(
    [
    Output('top10_reg-chart', 'figure'), 
    ],
    [
    Input('year_2-dropdown', 'value'),
    Input('param_2-dropdown', 'value'),
    ],
)
def graf_line_2(year_2,param_2):
    if year_2 == 'All':
        df_filt = df_month_table['All']['sum'].copy()
    else:
        df_filt =df_month_table[year_2]['sum'].copy()
        df_filt = df_filt.sort_values(ascending = False)
    if param_2 =='p_1':
        df_filt = df_filt.iloc[1:11]
    if param_2 =='p_2':
        df_filt = pd.merge(df_filt, reg[['region','area']], how='left',
                           left_index=True,  right_on ='region' )
        df_filt = df_filt.set_index('region')
        df_filt = 1000*df_filt['sum']/df_filt['area']
        df_filt = df_filt.sort_values(ascending = False)
        df_filt = df_filt.iloc[0:10]
    if param_2 =='p_3':
        df_filt = pd.merge(df_filt, reg[['region','population']], how='left',
                           left_index=True,  right_on ='region' )
        df_filt = df_filt.set_index('region')
        df_filt = 1000*df_filt['sum']/df_filt['population']
        df_filt = df_filt.sort_values(ascending = False)
        df_filt = df_filt.iloc[0:10]
    if param_2 =='p_4':
        df_filt = pd.merge(df_filt, reg[['region','population','area']], how='left',
                           left_index=True,  right_on ='region' )
        df_filt = df_filt.set_index('region')
        df_filt = df_filt['sum']/(df_filt['population']/df_filt['area'])
        df_filt = df_filt.sort_values(ascending = False)
        df_filt = df_filt.iloc[0:10] 
    fig_3 = fig_top_10(df_filt,param_2)
    return [fig_3]

@app.callback(
    [
    Output('dinamic-chart', 'figure')   
    ],
    [
    Input('year_3-dropdown', 'value'),
    Input('param_3-dropdown', 'value'),
    Input('region-dropdown', 'value'),
    ],
)
def graf_line_3(year_dropdown,param_3,region):
    filt_list = []
    df_filt = pd.DataFrame()
    if type(region) == str: 
        if year_dropdown == 'All':
            df_filt = df_month_table.iloc[1:6,:].copy()    
        else:
            df_filt = df_month_table[year_dropdown].copy() 
            df_filt = df_filt.sort_values(by='sum', ascending=False)
            df_filt = df_filt.iloc[1:6,:]
        df_filt = df_filt.fillna(0)
        df_filt =df_filt.loc[:,~(df_filt == 0).all(axis=0)]
        fig_4 = fig_dynamics(df_filt, param_3, year_dropdown) 
    if type(region) == list:
        filt_list = []  
        if year_dropdown == 'All':
            df_filt = df_month_table.copy() 
        else:
            df_filt = df_month_table[year_dropdown].sort_values(by='sum', ascending=False).copy()      
        if not region:
            filt_list += df_filt.iloc[1:6,:].index.tolist()
        if 'top' in region:
            filt_list += df_filt.iloc[1:6,:].index.tolist()
            region.remove('top')
        if 'All' in region:
            filt_list += ['All']
            region.remove('All')    
        if region:
            filt_list += region
            filt_list = list(set(filt_list))
        df_filt = df_filt.loc[filt_list].copy() 
        df_filt = df_filt.fillna(0)
        df_filt = df_filt.loc[:,~(df_filt == 0).all(axis=0)]
        fig_4 = fig_dynamics(df_filt, param_3, year_dropdown )
    return [fig_4]

if __name__ == '__main__':
    app.run(debug=True)


