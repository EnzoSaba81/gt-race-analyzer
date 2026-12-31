def format_lap_time(seconds):
    """returns a lap time as minutes:seconds"""
    minutes = int(seconds // 60)
    rest = seconds % 60
    return f"{minutes}:{rest:06.3f}"
