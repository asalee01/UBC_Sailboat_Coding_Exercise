def bound_to_180(angle):
    """Bounds the provided angle between [-180, 180) degrees.

    e.g.)
        bound_to_180(135) = 135.0
        bound_to_180(200) = -160.0

    Args:
        angle (float): The input angle in degrees.

    Returns:
        float: The bounded angle in degrees.
    """
    # IMPORTANT: Angles have no range so could be infinite so take remainer from 360 on input angle
    # for efficiency.

    new_angle = angle % 360
    result = 0

    # if angle is 180 then it will be pushed to -180 degrees as upper bound is not inclusive.
    if (new_angle == 180):
        result = -180
    # ANGLES GREATER THAN 180 OR LESS THAN -180 CASES
    # So angle greater than 180 is pushed to start from -180
    # 200 is incremented until 180 then the difference 20 is added to -180.
    elif (new_angle > 180):
        diff = new_angle - 180
        result = -180 + diff
    else:
        result = new_angle

    return result


def is_angle_between(first_angle, middle_angle, second_angle):
    """Determines whether an angle is between two other angles.

    e.g.)
        is_angle_between(0, 45, 90) = True
        is_angle_between(45, 90, 270) = False

    Args:
        first_angle (float): The first bounding angle in degrees.
        middle_angle (float): The angle in question in degrees.
        second_angle (float): The second bounding angle in degrees.

    Returns:
        bool: True when `middle_angle` is not in the reflex angle of `first_angle` and `second_angle`, false otherwise.
    """

    # reflex angle: 180 < reflex angle < 360.
    # need to bound angles as not same logic as numbers, use function above.
    # true when not a reflex of 1st & 2nd, so get difference of first & second angle
    # get difference between middle and first
    bounded_first_angle = bound_to_180(first_angle)
    bounded_middle_angle = bound_to_180(middle_angle)
    bounded_second_angle = bound_to_180(second_angle)
    diff_first_and_middle = bound_to_180(bounded_middle_angle - bounded_first_angle)
    diff_first_and_second = bound_to_180(bounded_second_angle - bounded_first_angle)
    if (diff_first_and_second >= 0):
        return 0 <= diff_first_and_middle <= diff_first_and_second
    else:
        return diff_first_and_second <= diff_first_and_middle <= 0
