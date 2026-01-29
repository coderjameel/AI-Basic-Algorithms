variables = ['A','B','C','D']
colors = ['Red','Green','Blue']

neighbors = {
    'A' : ['B','C'],
    'B' : ['A','C','D'],
    'C' : ['A','B','D'],
    'D' : ['B','C']
    }

def is_consistent(var, color, assignment):
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def backtrack(assignment={}):
    if len(assignment) == len(variables):
        return assignment

    unassigned = [ v for v in variables if v not in assignment]
    var = unassigned[0]
    for color in colors:
        if is_consistent(var,color,assignment):
            assignment[var] = color
            result = backtrack(assignment)
            if result:
                return result
            del assignment[var]
    return None

solution = backtrack()

print("Solution for map coloring CSP:")
print(solution)
