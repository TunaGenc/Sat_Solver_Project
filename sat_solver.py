class UserErrors:
    class FileFormatError(Exception):
        pass


class ArgumentProcessor :
    # will extract the adjacency matrices of the input graphs
    # the two graphs are seperated with two empty lines between entries with no empty lines beween them,
    # each entry corresponding to a vertex, having two objects; 
    # one a single integer indexed from 0, and a series of space seperated integer indexes corresponding to vertices.
    def processInputFile():
        print("Enter below the path of the file containing the input in the correct format.")
        userInputPath = input("Please enter : ")
        try:
            with open(userInputPath,"r") as file :
                current_graph = 0
                graphs = {}
                blankline = True 

                for line in file:
                    stripped_line = line.strip()

                    if not stripped_line:
                        if not blankline:
                            current_graph+=1
                        blankline = True
                        continue

                    blankline = False

                    processed_line = [int(v) for v in stripped_line.split()]

                    vertex = processed_line[0]
                    edges = graphs.setdefault(current_graph, [])

                    if len(processed_line) == 1:
                        processed_line.append(None)
                    for neighbour in processed_line[1:]:
                        edges.append((vertex,neighbour))

                if len(graphs) != 2:
                    raise UserErrors.FileFormatError()

                return graphs
                
        except FileNotFoundError:
            print("Please check the correctness of the path.")

        except UserErrors.FileFormatError:
            print("The file should contain 2 graphs.")       

        except ValueError:
            print("Vertices should be integers.")

    def graphToAdjacentjyMatrix(graphs):
        
        if graphs is None:
            return graphs
        
        matrices = []
        try:

            for graph_index in sorted(graphs):
                edges = graphs[graph_index]

                vertices = set()
                for vertex, neighbour in edges:
                    vertices.add(vertex)

                    if neighbour is not None:
                       vertices.add(neighbour)

                n = max(vertices) + 1
                if vertices != set(range(n)):
                    raise ValueError
                
                else:
                   matrix = [[0] * n for _ in range(n)]

                   for vertex, neighbour in edges:
                        if neighbour is not None:

                            matrix[vertex][neighbour] = 1

                   matrices.append(matrix)

            return matrices
        
        except ValueError:
            print("There is an error in the naming of the vertices.")
            return None
        
    def process():
        graphs = ArgumentProcessor.processInputFile()
        return ArgumentProcessor.graphToAdjacentjyMatrix(graphs)


    
class CNF_Translator:
    #will translate from an adjacency matrix to cnf, and from variable assignment to cnf.
    def generatePropositions(graphs):
        #vertices are numbered from 0, and in an isomorphic pair there are n of them in both.
        #So I used the formula v*n+u+1 to map pairs of values into a single one that starts from 1
        #since DIMACS requires the prop variables to start from 1.
        
        propositions = []
        n = len(graphs[0])

        for v in range(n):
            for u in range(n):
                propositions.append(v*n+u+1)        
                
        return propositions
    
    def generateClauses(variables,graphs):
        clauses = []

        #every vertex from the first graph is mapped to spme other vertex in the second graph.
        #and every vertex of the second graph has only one vertex from the first corresponding to it.

        return clauses
    
    def matrixToCNF(adjgraphs):
        
        if len(adjgraphs[0]) != len(adjgraphs[1]):
            print("The graphs given have two different vertex counts.They cannot be isomorphic.")
            return None

        
        cnf_encodeing_lines = []
        propositions = CNF_Translator.generatePropositions(adjgraphs)
        clauses = CNF_Translator.generateClauses(propositions,adjgraphs)

        cnf_encodeing_lines.append(f"p cnf {len(propositions)} {len(clauses)}")

        if len(clauses)>=1:
            for clause in clauses:
                cnf_encodeing_lines.append(f"{' '.join(map(str, clause))} 0")

        else:
            print("There is something wrong with clause generation.")
            return None
        
        return cnf_encodeing_lines

    def assignmentToCNF():
        ...

    def assignmentReport():
        ...

class SAT_SolverinatorClassThatIdkTheNameOfYet:
    ...#will run glucose on a cnf at sıome point


    
class AssignmentTranslator :
    ... # will convert the output of the satsolver to readeable format and or cnf

class Program :
    def Main():
        matrices = ArgumentProcessor.process() # Formatting the input so its ready to transalte into CNF clauses.
        if matrices: 
            encoded_instance = CNF_Translator.matrixToCNF(matrices)
            if encoded_instance:
                print(encoded_instance)




            else:
                return
        else:
            return
        




Program.Main()
