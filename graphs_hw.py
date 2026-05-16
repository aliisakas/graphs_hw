import numpy as np

# Задание 2. 
# Запрограммировать представления из заданий 1а-г 
# (в виде одно- или многомерных массивов, словарей и т. д.)

# Вершины: 0, 1, 2, 3, 4
# Дуги: 0->1, 0->3, 1->2, 1->3, 3->2, 4->0, 4->1, 4->3

# 1. Матрица смежности
# 1 = дуга исходящая из вершины

adj_matrix = np.array([
    [0, 1, 0, 1, 0],
    [0, 0, 1, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [1, 1, 0, 1, 0]
], dtype=int)

# 2. Матрица инцидентности
# столбцы - это дуги d0(0->1), d1(0->3), d2(1->2), d3(1->3), 
# d4(3->2), d5(4->0), d6(4->1), d7(4->3)
# 1 = дуга исходящая, -1 = дуга входящая в вершину

inc_matrix = np.array([
    [1,  1,  0,  0,  0, -1,  0,  0],
    [-1, 0,  1,  1,  0,  0, -1,  0],
    [0,  0, -1,  0, -1,  0,  0,  0],
    [0, -1,  0, -1,  1,  0,  0, -1],
    [0,  0,  0,  0,  0,  1,  1,  1]
], dtype=int)

# 3. Список смежности

adj_list = {
    0: [1, 3],
    1: [2, 3],
    2: [],
    3: [2],
    4: [0, 1, 3]
}

# 4. Список дуг

edge_list = [(4, 0), (3, 2), (1, 2), (1, 3), (0, 3), (4, 1), (0, 1), (4, 3)]

# 5. Упорядоченный список дуг

ordered_edge_list = [(0, 1), (0, 3), (1, 2), (1, 3), (3, 2), (4, 0), (4, 1), (4, 3)]



# Задание 3. 
# Написать функцию для просмотра дуг, исходящих из данной вершины. 
# В качестве аргументов: граф (может быть в различных представлениях), 
# название представления графа (матрица смежности, матрица инцидентности, 
# список смежности, список дуг, упорядоченный список дуг), 
# номер вершины. 
# На выходе: список кортежей вида (i, j), где i - вершина, из которой выходит дуга, 
# j - вершина, в которую входит дуга).

def get_outgoing_edges(graph, rep_type, vertex):
    outgoing_edges = []
    
    if rep_type == 'матрица смежности':
        for j in range(0, graph.shape[1]):
            if graph[vertex, j] == 1:
                outgoing_edges.append((vertex, j))

    elif rep_type == 'матрица инцидентности':
        edges_cols = np.where(graph[vertex] == 1)[0]
        for col in edges_cols:
            targ_v = np.where(graph[:, col] == -1)[0][0]
            outgoing_edges.append((vertex, targ_v))

    elif rep_type == 'список смежности':
        if vertex in graph:
            for j in graph[vertex]:
                outgoing_edges.append((vertex, j))
    
    elif (rep_type == 'список дуг') or (rep_type == 'упорядоченный список дуг'):
        for x, y in graph:
            if x == vertex:
                outgoing_edges.append((x, y))

    else:
        raise ValueError(f'Неизвестный тип представления: {rep_type}')
        
    return outgoing_edges



# Задание 4. 
# Написать функцию для перевода графа из одного представления в другое. 
# Аргументы функции: 
# граф, 
# название начального представления графа, 
# название требуемого представления графа (кроме упорядоченного списка дуг). 
# Функция должна вернуть граф в требуемом представлении.

def transform_graph(graph, from_rep, to_rep):
    if from_rep == to_rep:
        return graph
    
    edges_list = []

    # Посчитаем количество вершин графа
    num_ver = 0
    if (from_rep == 'матрица смежности') or (from_rep == 'матрица инцидентности'):
        num_ver = graph.shape[0]

    elif (from_rep == 'список смежности'):
        num_ver = len(graph)

    elif (from_rep == 'список дуг') or (from_rep == 'упорядоченный список дуг'):
        if len(graph) > 0:
            num_ver = max(max(x, y) for x, y in graph) + 1


    # Переводим любой тип в список дуг
    if from_rep == 'матрица смежности':
        for ver in range(0, graph.shape[0]):
            targ_v = np.where(graph[ver] == 1)[0]
            for t in targ_v:
                edges_list.append((ver, t))

    elif from_rep == 'матрица инцидентности':
        for d in range(0, graph.shape[1]):
            from_ver = np.where(graph[:, d] == 1)[0][0]
            to_ver = np.where(graph[:, d] == -1)[0][0]
            edges_list.append((from_ver, to_ver))

    elif from_rep == 'список смежности':
        for from_ver in graph:
            for to_ver in graph[from_ver]:
                edges_list.append((from_ver, to_ver))

    elif (from_rep == 'список дуг') or (from_rep == 'упорядоченный список дуг'):
        edges_list = graph

    else:
        raise ValueError(f'Неизвестный тип начального представления: {from_rep}')
    

    if to_rep == 'матрица смежности':
        new_adj_matrix = np.zeros(shape=(num_ver, num_ver), dtype=int)
        for x, y in edges_list:
            new_adj_matrix[x, y] = 1
        return new_adj_matrix
    
    elif to_rep == 'матрица инцидентности':
        new_inc_matrix = np.zeros(shape=(num_ver, len(edges_list)), dtype=int)
        for d, (x, y) in enumerate(edges_list):
            new_inc_matrix[x, d] = 1
            new_inc_matrix[y, d] = -1
        return new_inc_matrix
    
    elif to_rep == 'список смежности':
        new_adj_list = {i: [] for i in range(num_ver)}
        for x, y in edges_list:
            new_adj_list[x].append(y)
        return new_adj_list
    
    elif to_rep == 'список дуг':
        return edges_list
    
    else:
        raise ValueError(f'Неподдерживаемый тип требуемого представления: {to_rep}')