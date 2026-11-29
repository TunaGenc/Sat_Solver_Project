import subprocess
import argparse

class UserErrors:
    class FileFormatError(Exception):
        pass
    class EncodingError(Exception):
        pass


class ArgumentProcessor :

    def parseArguments():
        parser = argparse.ArgumentParser(description="Tests two graphs for isomorphism using the Glucose SAT solver.")
        parser.add_argument("--print-cnf", action="store_true", help="print the constructed CNF formula in DIMACS format")
        parser.add_argument("--stats", action="store_true", help="print statistics about glucoses progress")
        return parser.parse_args()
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
    #will translate from an adjacency matrix to cnf,
    # and from variable assignment to reportable ,readeable message.


    #vertices are numbered from 0, and in an isomorphic pair there are n of them in both.
    #So I used the formula v*n+u+1 to map pairs of values into a single one that starts from 1
    #since DIMACS requires the prop variables to start from 1.
    def propositionNum(v,u,n):
        return v*n+u+1
    
    def generateClauses(graphs):
        p = CNF_Translator.propositionNum
        clauses = []
        matrix1 = graphs[0]
        matrix2 = graphs[1]
        n = len(matrix1)

        for v in range(n): #every vertex of graph1 is mapped to at least one vertex of graph2.
            clauses.append([p(v, u, n) for u in range(n)])


        for v in range(n):# no vertex of graph1 is mapped to two different vertices.
            for u in range(n):
                for z in range(u + 1, n):
                    clauses.append([-p(v, u, n), -p(v, z, n)])

     
        for u in range(n): #no two vertices of graph1 are maped to the same vertex.
            for v in range(n):
                for w in range(v + 1, n):
                    clauses.append([-p(v, u, n), -p(w, u, n)])

      
        for u in range(n):# every vertex of graph2 has some vertex of graph1 mapped to it.
            clauses.append([p(v, u, n) for v in range(n)])

       
        for v in range(n):# v cannot map to u if exactly one of them has a loop.
            for u in range(n):
                if matrix1[v][v] != matrix2[u][u]:
                    clauses.append([-p(v, u, n)])

        
        for v in range(n): # adjacency is preserved in both directions.
            for w in range(v + 1, n):
                for u in range(n):
                    for z in range(n):
                        if u != z and (matrix1[v][w] != matrix2[u][z] or matrix1[w][v] != matrix2[z][u]):
                            clauses.append([-p(v, u, n), -p(w, z, n)])
      
        return clauses



    def writeCNF2File(cnf_encoding_lines,outputPath):
        try:
            if cnf_encoding_lines is None:
                raise UserErrors.EncodingError()

            with open(outputPath, "w") as file:
                file.write("\n".join(cnf_encoding_lines) + "\n")
            return outputPath        
        
        except UserErrors.EncodingError:
            return None
        
        except OSError:
            print("The file coulnt be written.")
            return None

        
    def encodeMatricesToCNF(adjgraphs):
        
        if len(adjgraphs[0]) != len(adjgraphs[1]):
            print("The graphs given have two different vertex counts.They cannot be isomorphic.")
            return None

        
        cnf_encoding_lines = []
        clauses = CNF_Translator.generateClauses(adjgraphs)

        cnf_encoding_lines.append(f"p cnf {len(adjgraphs[0])**2} {len(clauses)}")

        
        for clause in clauses:
            cnf_encoding_lines.append(' '.join(map(str, clause + [0])))

        
        return cnf_encoding_lines
    
    def matricesToCNFTranslator(matrices,outputPath="formula.cnf"):
        try:
            encoded_instance = CNF_Translator.encodeMatricesToCNF(matrices)
            return CNF_Translator.writeCNF2File(encoded_instance,outputPath=outputPath)
        except:
            return None     


class Glucose_SAT_Solver:
    # runs glucose on a .cnf file and reads the result file it writes.

    def runGlucose(formulaPath,glucosePath="./glucose",resultPath="result.txt",printStats=False):
        if formulaPath is None:
            return None

        try:
            completed = subprocess.run([glucosePath, formulaPath, resultPath], capture_output=not printStats, text=True)

        except OSError:
            print("Glucose could not be found.")
            return None
        
        if completed.returncode == 20:
            return (False, None)
        if completed.returncode != 10:
            print("Glucose did not exit normally.")
            return None
        
        with open(resultPath, "r") as file:
            status = file.readline().strip()
            model = file.read().split()

        if status == "UNSAT":
            print("Unsatisfiable")
            return (False,None)
        
        elif status == "SAT":
            assignment = []
            for i in model:
                if i != "0":
                    assignment.append(int(i))

            return (True, assignment)

    
class AssignmentTranslator :
    #Translates a variable assignment that is outputted from the glucose solver,if there is a valid assignment, to a mapping and reports it.

    def assignmentToMapping(assignment, n):
        mapping = {}
        for i in assignment:
            if i > 0:
                v, u = divmod(i - 1, n)
                mapping[v] = u

        return mapping



    def assignmentReport(assignment, matrices):

        n = len(matrices[0])
        mapping = AssignmentTranslator.assignmentToMapping(assignment, n)

        print("The graphs are isomorphic. One isomorphism is:")
        for v in sorted(mapping):
            print(f"  {v} -> {mapping[v]}")
        return mapping


class Program :
    def Main():
        args = ArgumentProcessor.parseArguments()

        matrices = ArgumentProcessor.process()# Formatting the input so its ready to transalte into CNF clauses.
        if matrices is None:
            return

        formula_path = CNF_Translator.matricesToCNFTranslator(matrices)# Trnsforming the formatted data to CNF
        if formula_path is None:
            return

        if args.print_cnf:
            with open(formula_path, "r") as file:
                print(file.read())

        result = Glucose_SAT_Solver.runGlucose(formulaPath=formula_path, printStats=args.stats)#Runs the glucose SAT solver on the cnf formula.
        if result is None:
            return

        is_satisfiable, assignment = result
        if not is_satisfiable:
            print("The graphs are not isomorphic.")
        else:
            AssignmentTranslator.assignmentReport(assignment, matrices) # Formats and prints the variable assignment if glucose generates one.

        




Program.Main()
