import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

# Example data
df = pd.DataFrame({
    "Category": ["A", "B", "C", "D"],
    "Value": [4, 1, 2, 7]
})

# Create a simple bar chart
fig = px.bar(df, x="Category", y="Value", title="Sample Bar Chart")

# Initialize the app
app = dash.Dash(__name__)

# Layout of the dashboard
app.layout = html.Div([
    html.H1("Sample Dashboard"),
    dcc.Graph(figure=fig),
    html.Div(
        "This is a sample dashboard created with Dash and Plotly.",
        style={"marginTop": "20px"}
    )
])

if __name__ == "__main__":
    app.run_server(debug=True)

