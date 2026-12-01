import threading as th

def create_thread(reference_function,param1,param2) -> None:
    """
    """
    th.Thread(target=reference_function,args=[param1,param2],daemon=True).start()

def parsing(element : str, spliter : str) -> tuple:
    
    elements : list = []
    for el in element.split(spliter):
        elements.append(int(el))

    return elements[0],elements[1]