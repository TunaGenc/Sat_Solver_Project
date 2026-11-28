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
    # one a single integer indexed from 1, and a list of comma seperated indexes
    def processInputFile():
        print("Enter below the path of the file containing the input in the correct format.")
        userInputPath = input("Please enter : ")
        try:
            with open(userInputPath,"r") as file :
                current_graph = 0
                for line in file.readlines():
                    if line.strip() == "":
                        current_graph+=1
                        ...
        except FileNotFoundError:
            print("Please check the correctness of the path.")
    

class ReportWriter :
    ... # will convert the output of the satsolver to readeable format and or cnf

class Program :
    def Main():
        inputfile = ArgumentProcessor.processInputFile()
