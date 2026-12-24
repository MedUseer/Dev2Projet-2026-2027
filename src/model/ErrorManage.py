class NotAllowedDomainError(Exception):
    """ """
    pass

class NotAllowedPosition(Exception):
    pass

class NotAvailableCell(Exception):
    pass

class NegativeValueError(Exception):
    pass

# dimensions grid part
class HeightGridDimensionsError(Exception):
    pass
class WidthGridDimensionsError(Exception):
    pass
class RowGridDimensionsError(Exception):
    pass
class ColGridDimensionsError(Exception):
    pass
class RowPositionError(Exception):
    pass
class ColPositionError(Exception):
    pass
class ParserError(Exception):
    pass