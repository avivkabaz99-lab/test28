import pandas as pd
import numpy as np

import plotly.express as px
import plotly.graph_objects as go
print("wait Aviv")



import dash
from dash import dcc, html, Input, Output

# Sample data for demonstration
np.random.seed(42)
df = pd.DataFrame({
    "Category": np.random.choice(['A', 'B', 'C'], size=100),
    "Value": np.random.randn(100)*10 + 50,
    "Date": pd.date_range(start='2023-01-01', periods=100)
})

# Initialize the Dash app
app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Interactive Dashboard Example", style={'textAlign': 'center'}),

    html.Div([
        html.Label("Select Category:"),
        dcc.Dropdown(
            id='category-dropdown',
            options=[{'label': cat, 'value': cat} for cat in df["Category"].unique()],
            value='A'
        ),
    ], style={'width': '48%', 'display': 'inline-block'}),

    html.Div([
        html.Label("Select Date Range:"),
        dcc.DatePickerRange(
            id='date-picker-range',
            min_date_allowed=df["Date"].min().date(),
            max_date_allowed=df["Date"].max().date(),
            start_date=df["Date"].min().date(),
            end_date=df["Date"].max().date()
        ),
    ], style={'width': '48%', 'display': 'inline-block', 'paddingLeft': 20}),

    dcc.Graph(id='line-plot'),

    html.Div([
        dcc.Graph(id='histogram'),
    ], style={'width': '49%', 'display': 'inline-block'}),

    html.Div([
        dcc.Graph(id='box-plot')
    ], style={'width': '49%', 'display': 'inline-block'})
])

@app.callback(
    Output('line-plot', 'figure'),
    Output('histogram', 'figure'),
    Output('box-plot', 'figure'),
    Input('category-dropdown', 'value'),
    Input('date-picker-range', 'start_date'),
    Input('date-picker-range', 'end_date'),
)
def update_graphs(selected_category, start_date, end_date):
    # Filter data by category and date
    dff = df[
        (df['Category'] == selected_category) & 
        (df['Date'] >= pd.to_datetime(start_date)) &
        (df['Date'] <= pd.to_datetime(end_date))
    ]

    # Line plot: Value vs Date
    line_fig = px.line(
        dff, x="Date", y="Value",
        title=f"Value over Time for Category {selected_category}"
    )

    # Histogram: Value distribution
    hist_fig = px.histogram(
        dff, x="Value", nbins=20,
        title=f"Value Distribution for Category {selected_category}"
    )

    # Box plot: Value
    box_fig = px.box(
        dff, y="Value",
        title=f"Value Boxplot for Category {selected_category}"
    )

    return line_fig, hist_fig, box_fig

if __name__ == '__main__':
    app.run_server(debug=True)