'''Класс для слоя подложки карты России'''
import numpy as np
import pandas as pd
import geopandas as gpd
import plotly.graph_objects as go
from shapely.geometry import Point
import plotly as plt

REGIONS = pd.read_parquet("data/russia_regions.parquet")

def convert_crs(x_arr, y_arr, to_crs='EPSG:32646', from_crs="EPSG:4326"):
    """Преобразование значений координат в массивах x_arr и y_arr
    из географической системы отсчёта from_crs в систему to_crs
    """
    data = [Point(x,y) for x,y in zip(x_arr, y_arr)]
    pts = gpd.GeoSeries(data, crs=from_crs).to_crs(to_crs)
    
    return pts.x, pts.y

class mapFigure(go.Figure):
    """ Шаблон фигуры для рисования поверх карты России
    """
    def __init__(self, 
        data=None, layout=None, frames=None, skip_invalid=False, 
        **kwargs 
    ):
        
        super().__init__(data, layout, frames, skip_invalid, **kwargs)

        # прорисовка регионов
        for i, r in REGIONS.iterrows():
            self.add_trace(go.Scatter(x=r.x, y=r.y,
                                      name=r.region,
                                      text=r.region,
                                      # color = [1],
                                      hoverinfo="text",
                                      line_color='grey',
                                      fill='toself',
                                      line_width=1,
                                      fillcolor='lightblue',
            ))
        color = plt.colors.sample_colorscale('Viridis', 201, low=0.5, high=1, colortype='rgb')
        self.add_trace(go.Scatter(  x=[0],y=[7894367], mode="markers",name='scale',
                                  marker=dict(  size=1,
                                            cmax=12000,
                                            cmin=0,
                                            color=[np.nan],
                                            colorbar=dict(
                                                title=dict(text="Кол-во полетов")
                                            ),
                                            colorscale=color),                                     
                                marker_opacity=0,
                                hoverinfo='none'))
        self.update_xaxes(visible=False)
        self.update_yaxes(visible=False, scaleanchor="x", scaleratio=1)
        self.update_layout(showlegend=False, dragmode='pan',
                           paper_bgcolor='#e5ecf6',
                           width=1450, height=550,
                           margin={'l': 0, 'b': 0, 't': 0, 'r': 0}) # отступы