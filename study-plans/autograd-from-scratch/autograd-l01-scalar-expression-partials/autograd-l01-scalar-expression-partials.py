def scalar_expression_partials(a: float, b: float, c: float, h: float) -> tuple[float, float, float, float]:
    """
    Returns the expression value and numerical partials for a, b, and c.
    """

    z = lambda a, b, c: a*b+c
    return [z(a, b, c), (z(a+h, b, c) - z(a,b,c))/h, (z(a, b+h, c) - z(a,b,c))/h, (z(a, b, c+h) - z(a,b,c))/h, ]
