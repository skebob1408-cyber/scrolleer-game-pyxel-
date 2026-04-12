def collision(point, rect):
    if ((rect.x <= point.x) and (point.x <= rect.x + rect.w)) and ((rect.y <= point.y) and (point.y <= rect.y + rect.h)):
        return True
    else:
        return False
