from solar_opt.geometry import dist, place_relays_on_segment, relays_needed_for_edge

def test_dist():
    assert abs(dist((0,0),(3,4)) - 5.0) < 1e-9

def test_relays_needed():
    assert relays_needed_for_edge(25) == 0
    assert relays_needed_for_edge(50) == 0
    assert relays_needed_for_edge(51) == 1

def test_place_relays():
    a=(0,0); b=(100,0)
    n=1
    pts = place_relays_on_segment(a,b,n)
    assert len(pts)==1
    assert abs(pts[0][0]-50) < 1e-9
