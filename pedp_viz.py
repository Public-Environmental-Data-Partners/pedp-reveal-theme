"""
PEDP Visualization Styling Library

Provides consistent theming for Plotly charts matching the PEDP brand identity.
Used in Quarto RevealJS presentations.
"""

import plotly.graph_objects as go
import plotly.io as pio

# =============================================================================
# COLOR PALETTE
# =============================================================================

COLORS = {
    # Primary brand colors
    "offblack": "#42413D",
    "muted_brown": "#6D6659",
    "dark_green": "#324A3D",
    "light_green": "#C4EDAC",
    "medium_green": "#7AC473",
    "beige": "#EBE4DB",
    "offwhite": "#FFFCF8",
    "warm_beige": "#DFD7CB",

    # Accent colors
    "accent_blue": "#7CA9D8",
    "accent_purple": "#9B7FB8",
    "warning": "#E8B563",
    "error": "#D88888",
}

# Semantic color mappings
SEMANTIC_COLORS = {
    "primary": COLORS["medium_green"],
    "secondary": COLORS["muted_brown"],
    "background": COLORS["offwhite"],
    "text": COLORS["offblack"],
    "grid": COLORS["warm_beige"],
    "success": COLORS["medium_green"],
    "info": COLORS["accent_blue"],
    "warning": COLORS["warning"],
    "danger": COLORS["error"],
}

# Color sequences for multi-series charts
COLOR_SEQUENCE = [
    COLORS["medium_green"],
    COLORS["accent_blue"],
    COLORS["warning"],
    COLORS["muted_brown"],
    COLORS["accent_purple"],
    COLORS["dark_green"],
    COLORS["light_green"],
]

# =============================================================================
# TYPOGRAPHY
# =============================================================================

FONTS = {
    "sans": "Figtree, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif",
    "serif": "'Source Serif 4', Georgia, serif",
}

FONT_SIZES = {
    "title": 24,
    "subtitle": 16,
    "axis_title": 14,
    "axis_tick": 12,
    "legend": 12,
    "annotation": 11,
}

# =============================================================================
# DIMENSIONS (for RevealJS 1920x1080 slides)
# =============================================================================

DIMENSIONS = {
    "full_width": 1400,
    "half_width": 650,
    "third_width": 420,
    "height": 500,
    "height_small": 400,
    "height_tall": 600,
}

# =============================================================================
# PLOTLY TEMPLATE
# =============================================================================

def get_plotly_template():
    """
    Returns a Plotly template dictionary matching PEDP brand.

    Usage:
        fig.update_layout(template=get_plotly_template())
    """
    return {
        "layout": {
            # Background
            "paper_bgcolor": COLORS["offwhite"],
            "plot_bgcolor": COLORS["offwhite"],

            # Typography
            "font": {
                "family": FONTS["sans"],
                "size": FONT_SIZES["axis_tick"],
                "color": COLORS["offblack"],
            },
            "title": {
                "font": {
                    "family": FONTS["sans"],
                    "size": FONT_SIZES["title"],
                    "color": COLORS["offblack"],
                },
                "x": 0,
                "xanchor": "left",
            },

            # Axes
            "xaxis": {
                "showgrid": True,
                "gridcolor": COLORS["warm_beige"],
                "gridwidth": 1,
                "showline": True,
                "linecolor": COLORS["warm_beige"],
                "linewidth": 1,
                "tickfont": {
                    "family": FONTS["sans"],
                    "size": FONT_SIZES["axis_tick"],
                    "color": COLORS["offblack"],
                },
                "title": {
                    "font": {
                        "family": FONTS["sans"],
                        "size": FONT_SIZES["axis_title"],
                        "color": COLORS["muted_brown"],
                    },
                },
            },
            "yaxis": {
                "showgrid": True,
                "gridcolor": COLORS["warm_beige"],
                "gridwidth": 1,
                "showline": False,
                "tickfont": {
                    "family": FONTS["sans"],
                    "size": FONT_SIZES["axis_tick"],
                    "color": COLORS["offblack"],
                },
                "title": {
                    "font": {
                        "family": FONTS["sans"],
                        "size": FONT_SIZES["axis_title"],
                        "color": COLORS["muted_brown"],
                    },
                },
            },

            # Legend
            "legend": {
                "font": {
                    "family": FONTS["sans"],
                    "size": FONT_SIZES["legend"],
                    "color": COLORS["offblack"],
                },
                "bgcolor": "rgba(255, 252, 248, 0.8)",
                "bordercolor": COLORS["warm_beige"],
                "borderwidth": 1,
            },

            # Color sequence
            "colorway": COLOR_SEQUENCE,

            # Margins
            "margin": {
                "l": 60,
                "r": 40,
                "t": 60,
                "b": 50,
            },

            # Hover
            "hoverlabel": {
                "bgcolor": COLORS["offwhite"],
                "bordercolor": COLORS["medium_green"],
                "font": {
                    "family": FONTS["sans"],
                    "size": FONT_SIZES["annotation"],
                    "color": COLORS["offblack"],
                },
            },
        },
    }


def register_pedp_template():
    """
    Registers the PEDP template globally with Plotly.

    After calling this, you can use: template="pedp"
    """
    pio.templates["pedp"] = get_plotly_template()


# =============================================================================
# CHART HELPER FUNCTIONS
# =============================================================================

def apply_pedp_style(fig, width=None, height=None, show_legend=True):
    """
    Apply PEDP styling to an existing Plotly figure.

    Args:
        fig: Plotly figure object
        width: Chart width (default: DIMENSIONS["full_width"])
        height: Chart height (default: DIMENSIONS["height"])
        show_legend: Whether to show legend

    Returns:
        Updated figure
    """
    width = width or DIMENSIONS["full_width"]
    height = height or DIMENSIONS["height"]

    template = get_plotly_template()

    fig.update_layout(
        template=template,
        width=width,
        height=height,
        showlegend=show_legend,
    )

    return fig


def create_bar_chart(data, x, y, color=None, orientation="v",
                     title=None, x_label=None, y_label=None,
                     text_auto=False, **kwargs):
    """
    Create a styled bar chart.

    Args:
        data: List of dicts or pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        color: Bar color (default: medium_green)
        orientation: 'v' for vertical, 'h' for horizontal
        title: Chart title
        x_label: X-axis label
        y_label: Y-axis label
        text_auto: Show values on bars

    Returns:
        Plotly figure
    """
    import plotly.express as px
    import pandas as pd

    if isinstance(data, list):
        data = pd.DataFrame(data)

    color = color or COLORS["medium_green"]

    fig = px.bar(
        data,
        x=x,
        y=y,
        orientation=orientation,
        text_auto=text_auto,
        **kwargs
    )

    fig.update_traces(marker_color=color)

    apply_pedp_style(fig)

    if title:
        fig.update_layout(title_text=title)
    if x_label:
        fig.update_xaxes(title_text=x_label)
    if y_label:
        fig.update_yaxes(title_text=y_label)

    return fig


def create_line_chart(data, x, y, color=None,
                      title=None, x_label=None, y_label=None,
                      markers=True, fill=None, **kwargs):
    """
    Create a styled line chart.

    Args:
        data: List of dicts or pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        color: Line color (default: dark_green)
        title: Chart title
        markers: Show markers on data points
        fill: Fill area ('tozeroy', 'tonexty', None)

    Returns:
        Plotly figure
    """
    import plotly.express as px
    import pandas as pd

    if isinstance(data, list):
        data = pd.DataFrame(data)

    color = color or COLORS["dark_green"]

    fig = px.line(
        data,
        x=x,
        y=y,
        markers=markers,
        **kwargs
    )

    fig.update_traces(
        line=dict(color=color, width=3),
        marker=dict(size=8, color=color),
    )

    if fill:
        fig.update_traces(fill=fill, fillcolor=COLORS["light_green"])

    apply_pedp_style(fig)

    if title:
        fig.update_layout(title_text=title)
    if x_label:
        fig.update_xaxes(title_text=x_label)
    if y_label:
        fig.update_yaxes(title_text=y_label)

    return fig


def create_area_chart(data, x, y, color=None, line_color=None,
                      title=None, x_label=None, y_label=None, **kwargs):
    """
    Create a styled area chart.

    Args:
        data: List of dicts or pandas DataFrame
        x: Column name for x-axis
        y: Column name for y-axis
        color: Fill color (default: light_green)
        line_color: Line color (default: medium_green)
        title: Chart title

    Returns:
        Plotly figure
    """
    import plotly.express as px
    import pandas as pd

    if isinstance(data, list):
        data = pd.DataFrame(data)

    color = color or COLORS["light_green"]
    line_color = line_color or COLORS["medium_green"]

    fig = px.area(
        data,
        x=x,
        y=y,
        **kwargs
    )

    fig.update_traces(
        fillcolor=color,
        line=dict(color=line_color, width=3),
    )

    apply_pedp_style(fig)

    if title:
        fig.update_layout(title_text=title)
    if x_label:
        fig.update_xaxes(title_text=x_label)
    if y_label:
        fig.update_yaxes(title_text=y_label)

    return fig


# =============================================================================
# ANIMATION HELPERS
# =============================================================================

def add_entrance_animation(fig, duration=500):
    """
    Add entrance animation to figure.

    Args:
        fig: Plotly figure
        duration: Animation duration in milliseconds

    Returns:
        Updated figure
    """
    fig.update_layout(
        transition_duration=duration,
    )
    return fig


def add_play_button(fig, duration=500):
    """
    Add a play button for animated charts.

    Args:
        fig: Plotly figure
        duration: Animation frame duration

    Returns:
        Updated figure
    """
    fig.update_layout(
        updatemenus=[{
            "type": "buttons",
            "showactive": False,
            "y": 1.15,
            "x": 0,
            "xanchor": "left",
            "buttons": [{
                "label": "Play",
                "method": "animate",
                "args": [None, {
                    "frame": {"duration": duration, "redraw": True},
                    "fromcurrent": True,
                    "transition": {"duration": duration // 2}
                }]
            }]
        }]
    )
    return fig


# =============================================================================
# MONTH ORDER HELPER
# =============================================================================

MONTH_ORDER = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
               "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

QUARTER_ORDER = ["Q1", "Q2", "Q3", "Q4"]


# Register template on import
register_pedp_template()
