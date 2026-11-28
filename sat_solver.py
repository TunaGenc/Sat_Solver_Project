class UserErrors:
    class FileFormatError(Exception):
        pass



class CNF_Translator:
    #will translate from an adjacency matrix to cnf, and from variable assignment to cnf.

    def matrixToCNF():
        ...

    def assignmentToCNF():
        ...

    def assignmentReport():
        ...

class SAT_SolverinatorClassThatIdkTheNameOfYet:
    ...#will run glucose on a cnf at sıome point
class ArgumentProcessor :
    # will extract the adjacency matrices of the input graphs
    # the two graphs are seperated with two empty lines between entries with no empty lines beween them,
    # each entry corresponding to a vertex, having two objects; 
    # one a single integer indexed from 0, and a series of space seperated indexes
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

                    processed_line = stripped_line.split()

                    vertex = processed_line[0]
                    edges = graphs.setdefault(current_graph, [])

                    if len(processed_line) == 1:
                        processed_line.append("")
                    for neighbour in processed_line[1:]:
                        edges.append((vertex,neighbour))

                if len(graphs) != 2:
                    raise UserErrors.FileFormatError()

                return graphs
                
        except FileNotFoundError:
            print("Please check the correctness of the path.")
            

        except UserErrors.FileFormatError:
            print("The file should contain 2 graphs.")

    def graphToAdjacentjyMatrix():
        ...
        
class ReportWriter :
    ... # will convert the output of the satsolver to readeable format and or cnf

class Program :
    def Main():
        inputFileGraphs = ArgumentProcessor.processInputFile()
        if inputFileGraphs is None:
            print("There was an error in the processing of the arguments.Please try again.")
            return 
        
        print(inputFileGraphs)




Program.Main()
