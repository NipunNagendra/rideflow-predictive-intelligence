#visualize bounding boxes around Columbia University
# copied directly from plotly example lol


import plotly.graph_objects as go


def make_box_trace(name, lat_min, lat_max, lon_min, lon_max, line_color):
    """Create a rectangular polygon trace for a bounding box."""
    lats = [lat_min, lat_max, lat_max, lat_min, lat_min]
    lons = [lon_min, lon_min, lon_max, lon_max, lon_min]

    return go.Scattermapbox(
        lat=lats,
        lon=lons,
        mode="lines",
        fill="none",
        name=name,
        line=dict(width=2, color=line_color),
    )


def main():
    center_lat, center_lon = 40.8075, -73.9626

    fig = go.Figure()

    # 1) Core Columbia campus
    core_lat_min = 40.8055
    core_lat_max = 40.8095
    core_lon_min = -73.9646
    core_lon_max = -73.9606

    fig.add_trace(
        make_box_trace(
            "Core campus",
            core_lat_min,
            core_lat_max,
            core_lon_min,
            core_lon_max,
            "red",
        )
    )

    nb_lat_min = 40.8035
    nb_lat_max = 40.8115
    nb_lon_min = -73.9666
    nb_lon_max = -73.9586

    fig.add_trace(
        make_box_trace(
            "Columbia + Barnard area",
            nb_lat_min,
            nb_lat_max,
            nb_lon_min,
            nb_lon_max,
            "orange",
        )
    )

    gr_lat_min = 40.8005
    gr_lat_max = 40.8145
    gr_lon_min = -73.9706
    gr_lon_max = -73.9546

    fig.add_trace(
        make_box_trace(
            "Greater Morningside Heights",
            gr_lat_min,
            gr_lat_max,
            gr_lon_min,
            gr_lon_max,
            "blue",
        )
    )

    fig.update_layout(
        title="Columbia University Region – Taxi Filter Bounding Boxes",
        mapbox=dict(
            style="open-street-map",
            center=dict(lat=center_lat, lon=center_lon),
            zoom=14,
        ),
        margin=dict(l=0, r=0, t=40, b=0),
        legend=dict(x=0.01, y=0.99, bgcolor="rgba(255,255,255,0.8)"),
    )

    fig.write_html("columbia_region_map.html", auto_open=True)


if __name__ == "__main__":
    main()
