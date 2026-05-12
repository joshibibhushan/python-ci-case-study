import pytest

from ci_case_study.coordinates import angular_separation_deg, filter_sources_in_cone


def test_angular_separation_is_zero_for_identical_positions() -> None:
    assert angular_separation_deg(150.0, 2.0, 150.0, 2.0) == 0.0


def test_angular_separation_matches_one_degree_on_equator() -> None:
    separation = angular_separation_deg(10.0, 0.0, 11.0, 0.0)
    assert separation == pytest.approx(1.0)


def test_filter_sources_in_cone_includes_source_on_radius_boundary() -> None:
    source = {"id": "boundary", "ra": 11.0, "dec": 0.0}
    matches = filter_sources_in_cone([source], center_ra=10.0, center_dec=0.0, radius_deg=1.0)
    assert matches == [source]
