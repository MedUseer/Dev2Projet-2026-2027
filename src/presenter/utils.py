def parsing(element : str, spliter : str) -> tuple:
    
    elements : list = []
    for el in element.split(spliter):
        elements.append(int(el))

    return elements[0],elements[1]