from standard_calc import bound_to_180, is_angle_between


""" Tests for bound_to_180() """


def test_bound_positive1():
    assert bound_to_180(0) == 0


def test_bound_positive2():
    assert bound_to_180(65) == 65


def test_bound_positive3():
    assert bound_to_180(365) == 5


def test_bound_positive4():
    assert bound_to_180(9093) == 93


def test_bound_positive5():
    assert bound_to_180(9193) == -167


def test_bound_basic_upper_bound_1():
    assert bound_to_180(180) == -180


def test_bound_upper_bound_2():
    assert bound_to_180(179.99) == 179.99


def test_bound_upper_bound_3():
    assert bound_to_180(180.001) == -179.999


def test_bound_negative1():
    assert bound_to_180(-180) == -180


def test_bound_negative2():
    assert bound_to_180(-90) == -90


def test_bound_negative3():
    assert bound_to_180(-360) == 0


def test_bound_negative4():
    assert bound_to_180(-180.001) == 179.999


def test_bound_negative5():
    assert bound_to_180(-3160) == 80


def test_bound_negative6():
    assert bound_to_180(-3250) == -10


def test_bound_high_precision_positive():
    assert bound_to_180(179.9999999999) == 179.9999999999


def test_bound_high_precision_negative():
    assert bound_to_180(-180.0000000001) == 179.9999999999


""" Tests for is_angle_between() """


def test_between_basic1():
    assert is_angle_between(0, 1, 2)


def test_between_basic2():
    assert is_angle_between(0, 45, 90)


def test_between_basic3():
    assert not is_angle_between(45, 90, 270)


def test_between_basic4():
    assert is_angle_between(0, 90, 90)


def test_between_basic5():
    assert is_angle_between(90, 90, 180)


def test_between_basic6():
    assert not is_angle_between(0, 270, 90)


def test_between_basic7():
    assert not is_angle_between(45, 350, 90)


def test_between_basic8():
    assert is_angle_between(350, 0, 10)


def test_between_basic9():
    assert not is_angle_between(350, 20, 10)


def test_between_basic10():
    assert is_angle_between(370, 400, 450)


def test_between_edge_case1():
    assert not is_angle_between(0, 180, 90)


def test_between_edge_case2():
    assert not is_angle_between(0, -180, 90)
