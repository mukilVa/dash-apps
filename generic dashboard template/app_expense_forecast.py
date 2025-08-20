# app_expense_forecast.py - Standalone Expense & Forecast Dashboard
import dash
from dash import html, dcc, Input, Output, no_update
import plotly.graph_objs as go
import pandas as pd
from datetime import datetime, timedelta

# Sample data for expenses and cash flow
categories = ['Rent', 'Salaries', 'Utilities', 'Supplies', 'Other']
expenses = [1200, 3500, 400, 600, 300]

cash_flow_dates = pd.date_range(datetime.today() - timedelta(days=10), periods=11).strftime('%Y-%m-%d')
cash_in = [5000, 4000, 4500, 4800, 4700, 4900, 5100, 5300, 5200, 5400, 5500]
cash_out = [3000, 3200, 3100, 3300, 3400, 3500, 3600, 3700, 3800, 3900, 4000]
cash_balance = [cash_in[i] - cash_out[i] for i in range(len(cash_in))]

# Sample transactions table
tx_data = pd.DataFrame({
    'Date': pd.date_range(datetime.today() - timedelta(days=10), periods=11).strftime('%Y-%m-%d'),
    'Description': [f'Transaction {i+1}' for i in range(11)],
    'Amount': [(-1)**i * (100 + i*20) for i in range(11)]
})

# Simple modern navbar
def Navbar():
    return html.Nav([
        html.Div("Expense & Forecast Dashboard", style={
            "fontWeight": "bold", "fontSize": "2rem", "color": "#fff"
        })
    ], style={
        "background": "#2d3e50", "padding": "1rem 2rem", "borderRadius": "1rem 1rem 0 0", "marginBottom": "2vh"
    })

# Pie chart for expense breakdown
def pie_chart_figure():
    fig = go.Figure([
        go.Pie(labels=categories, values=expenses, hole=0.4)
    ])
    fig.update_layout(title="Expense Breakdown", margin=dict(l=30, r=30, t=40, b=30),
                     paper_bgcolor="#f8fafc", font=dict(family="Segoe UI, sans-serif", size=14))
    return fig

# Waterfall/area chart for cash flow
def area_chart_figure():
    fig = go.Figure([
        go.Scatter(x=cash_flow_dates, y=cash_in, fill=None, mode='lines+markers', name='Cash In', line=dict(color='#2ecc40')),
        go.Scatter(x=cash_flow_dates, y=cash_out, fill=None, mode='lines+markers', name='Cash Out', line=dict(color='#ff4136')),
        go.Scatter(x=cash_flow_dates, y=cash_balance, fill='tozeroy', mode='lines', name='Net Balance', line=dict(color='#0074d9', dash='dot'))
    ])
    fig.update_layout(title="Cash Flow (Area)", margin=dict(l=30, r=30, t=40, b=30),
                     paper_bgcolor="#f8fafc", plot_bgcolor="#f8fafc", font=dict(family="Segoe UI, sans-serif", size=14))
    return fig

# Transactions table
def TransactionsTable():
    return html.Table([
        html.Thead(html.Tr([html.Th(col) for col in tx_data.columns])),
        html.Tbody([
            html.Tr([
                html.Td(tx_data.iloc[i][col]) for col in tx_data.columns
            ]) for i in range(len(tx_data))
        ])
    ], style={"width": "100%", "background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "marginBottom": "2vh", "padding": "1rem"})

# Simple forecasting widget (moving average)
def ForecastWidget():
    window = 3
    forecast = pd.Series(cash_balance).rolling(window=window).mean().fillna('')
    return html.Div([
        html.H4("3-Day Moving Average Forecast", style={"color": "#888"}),
        html.Ul([
            html.Li(f"{cash_flow_dates[i]}: {forecast[i]:.2f}" if forecast[i] != '' else f"{cash_flow_dates[i]}: N/A") for i in range(len(forecast))
        ], style={"listStyle": "none", "padding": 0, "margin": 0})
    ], style={"background": "#fff", "borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "padding": "1rem", "marginBottom": "2vh"})

# App layout
app = dash.Dash(__name__)
app.title = "Expense & Forecast Dashboard"

app.layout = html.Div([
    Navbar(),
    html.Div([
        html.Div([
            dcc.Graph(figure=pie_chart_figure(), style={"borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "background": "#fff", "padding": "1rem"})
        ], style={"width": "30vw", "display": "inline-block", "verticalAlign": "top"}),
        html.Div([
            dcc.Graph(figure=area_chart_figure(), style={"borderRadius": "1rem", "boxShadow": "0 2px 8px #e0e0e0", "background": "#fff", "padding": "1rem"})
        ], style={"width": "60vw", "display": "inline-block", "verticalAlign": "top"}),
    ], style={"display": "flex", "gap": "2vw", "justifyContent": "center", "marginBottom": "2vh"}),
    html.Div([
        html.Div([
            TransactionsTable()
        ], style={"width": "60vw", "display": "inline-block", "verticalAlign": "top", "marginRight": "2vw"}),
        html.Div([
            ForecastWidget()
        ], style={"width": "30vw", "display": "inline-block", "verticalAlign": "top"}),
    ], style={"display": "flex", "gap": "2vw", "justifyContent": "center"}),
], style={"minHeight": "100vh", "background": "#e9ecef", "padding": "2vw"})

if __name__ == "__main__":
    app.run(debug=True, port=5002)
