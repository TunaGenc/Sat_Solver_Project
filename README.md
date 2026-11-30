# THE GRAPH ISOMORPHISM SAT SOLVER

## Problem description

### Parameters

The input consists of two directed graphs

$$
G_1 = (V_1, E_1), \qquad G_2 = (V_2, E_2),
$$

where $V_i$ is a finite set of vertices and $E_i \subseteq V_i \times V_i$ is a set of edges (ordered pairs of vertices).
An edge $(v, w) \in E_i$ goes from $v$ to $w$.
We then have  $n_i = |V_i|$ for the number of vertices of $G_i$.

### Question

Is there an isomorphism between the two graphs,in other words; is there a bijection $f : V_1 \to V_2$ such that


$$
(v, w) \in E_1 \iff (f(v), f(w)) \in E_2 \qquad \text{for all } v, w \in V_1 
$$

Such a bijection is called an isomorphism. If $n_1 \neq n_2$, no bijection exists and the answer is no.
Otherwise we have $n = n_1 = n_2$. If the answer is yes, the program also outputs one isomorphism $f$.


### Decision variables

For every $v \in V_1$ and $u \in V_2$ there is a variable $x_{v,u}$, which is true if and only if $f(v) = u$.
This gives us  $n^2$ variables.


### Constraints

1. Every vertex of $G_1$ is mapped to some vertex:
$\bigvee_{u \in V_2} x_{v,u}$ for every $v \in V_1$.
2. No vertex of $G_1$ is mapped to two vertices:
$\neg x_{v,u} \lor \neg x_{v,z}$ for every $v \in V_1$ and $u \neq z$.
3. No two vertices of $G_1$ are mapped to the same vertex:
$\neg x_{v,u} \lor \neg x_{w,u}$ for every $u \in V_2$ and $v \neq w$.
4. Every vertex of $G_2$ has some vertex mapped to it:
$\bigvee_{v \in V_1} x_{v,u}$ for every $u \in V_2$.
5. Loops are preserved:
$\neg x_{v,u}$ for every $v, u$ such that exactly one of $(v, v) \in E_1$ and $(u, u) \in E_2$ holds.
6. Edges between distinct vertices are preserved:
$\neg x_{v,u} \lor \neg x_{w,z}$ for every $v \neq w$ and $u \neq z$ such that exactly one of $(v, w) \in E_1$ and $(u, z) \in E_2$ holds.

### Link to problem's Wikipedia Page
You can find the entry related to the problem here : https://en.wikipedia.org/wiki/Graph_isomorphism_problem

## CNF encoding

### Vertices and variables

In the input ,the vertices of each graph are numbered $V_1 = V_2 = \lbrace 0, 1, \dots, n - 1 \rbrace$.
DIMACS requires the variables to be numbered from $1$, so the variable $x_{v,u}$ gets the number

$$
\mathrm{num}(v, u) = v \cdot n + u + 1 .
$$

Since $0 \le u \le n - 1$, the number $v \cdot n + u$ is the pair $(v, u)$ written in base $n$, so different pairs get different numbers.
The smallest number is $\mathrm{num}(0, 0) = 1$ and the largest is $\mathrm{num}(n - 1, n - 1) = n^2$, so the variables are exactly $1, \dots, n^2$.
When reading the solver's answer, a true variable $k$ is decoded back as

$$
v = \left\lfloor \frac{k - 1}{n} \right\rfloor, \qquad u = (k - 1) \bmod n ,
$$

which gives the mapping $f(v) = u$.

### Encoding Format

Glucose reads the formula in DIMACS CNF format, which the script writes to `formula.cnf`.
The first line is the header `p cnf <variables> <clauses>`, here `p cnf` $n^2$ followed by the number of clauses.
Every following line is one clause: the numbers of its literals separated by spaces, with a negative number for a negated variable, ending with `0`.


### Clauses

Every constraint from the problem description is already a clause, so the formula is their conjunction.
Constraints 1 and 4 are clauses of length $n$, constraint 5 consists of unit clauses and the rest are clauses of length $2$.

Constraint 2 is generated only for $u < z$ and constraint 3 only for $v < w$, since the clause for the pair in the other order is the same clause.
Constraint 6 is generated only for $v < w$, but each clause checks both directions at once:
$\neg x_{v,u} \lor \neg x_{w,z}$ is added if the edge $v \to w$ disagrees with $u \to z$ or the edge $w \to v$ disagrees with $z \to u$.
The case $u = z$ is skipped, because constraint 3 already forbids mapping $v$ and $w$ to the same vertex.



### Alternatives

- **Edge-based clauses instead of constraint 6.** Instead of forbidding every combination $f(v) = u$, $f(w) = z$ whose edges disagree, we could require directly that edges are mapped to edges.
For every edge $(v, w) \in E_1$ and every $u \in V_2$:

$$
\neg x_{v,u} \lor \bigvee_{z : (u, z) \in E_2} x_{w,z} 
$$

which would mean "if $v$ goes to $u$, then $w$ must go to a neighbour of $u$".
Together with the same clauses for the edges of $G_2$, this also guarantees that non-edges are mapped to non-edges.
Loops are included automatically as edges $(v, v)$.

*Advantage:* about $n \cdot (|E_1| + |E_2|)$ clauses instead of $O(n^4)$, which is rather small for sparse graphs.

*Why it was not used:* the clauses are longer and harder to check, and constraint 6 follows the definition of isomorphism directly.
Constraint 6 also lets the solver react immediately: as soon as $f(v) = u$ is chosen, every conflicting $f(w) = z$ is ruled out.

- **Shorter "at most one" encodings for constraints 2 and 3.** Constraints 2 and 3 each say "at most one of $n$ variables is true".
The pairwise encoding used here forbids every pair, which needs $\binom{n}{2}$ clauses per vertex.
The sequential counter encoding instead woudl add helper variables $s_1, \dots, s_{n-1}$, where $s_i$ would mean "one of the first $i$ variables is true".
For variables $y_1, \dots, y_n$ it would use the clauses

$$
\neg y_1 \lor s_1, \qquad \neg y_i \lor s_i, \quad \neg s_{i-1} \lor s_i, \quad \neg y_i \lor \neg s_{i-1} \quad (1 < i < n), \qquad \neg y_n \lor \neg s_{n-1},
$$

which would mean "if $y_i$ is true, something up to $i$ is true", "once something is true, it stays true for larger $i$" and " $y_i$ cannot be true if something before it already is".

*Advantage:* $3n - 4$ clauses per vertex instead of $\binom{n}{2}$, so $O(n^2)$ clauses in total for constraints 2 and 3 instead of $O(n^3)$.

*Why it was not used:* constraint 6 has $O(n^4)$ clauses, so this would barely changes the size of the whole formula
It also adds $2n(n - 1)$ extra variables, which would have to be ignored when reading the mapping from the solution.

## User Documentation

### Requirements

Requires Pyhton 3 and Glucose to run.

Glucose must be in the same folder as sat_solver.py

### Usage

Can be ran with 
```
python sat_solver.py [--print-cnf] [--stats]
```
'--stats' has glucose show information about the SAT solver, and '--print-cnf' has the script print out the generated formula to standart output.Both are optional arguments.

When ran,the program will ask the input files path.

### Input Format

The instance found in the input file should be constructed according to the specifications that follow:
1. There must be two graphs seperated by blank lines.
2. Each line is a vertex followed by the vertices it has an edge to.
3. Vertices are integer numbers numbered from 0 increasing.
4. Every vertex from 0 to the largest number must appear
5. An isolated vertex is a line with only its number.
6. An undirected edge must be listed under both of its vertices, i.e. as two directed edges.
7. A loop is written by listing a vertex in its own line, e.g. `2 2 5`.

### Output Format

If the graphs are isomorphic,the program prints one isomorphism between them, with lines v ->u for each vertex meaning the isomorphism maps v to u.Otherwise it prints "The graphs are not isomorphic.".
Invalid inputs are reported with error messages.
The formatted cnf encoding and the resulting variable assignment are saved in the formula.cnf and result.txt files respectively.

## Instances

The folder "Instances" contains 5 instances. 3 are satisfieable,2 are unsatisfiable, and all are written in the required format prescribed under Input Format section above.
- satisfiable_instance1.txt   : two drawings of a path on three vertices.
- satisfiable_instance2.txt   : a triangle with a self loop and a extra vertex.
- unsatisfiable_instance1.txt : a path of three vertices and a triangle.
- unsatisfiable_instance2.txt : the same as satisfiable_instance2.txt, but the second graph has one extra loop.
- biginstance.txt             : a random graph with a random relabeling of it that takes 12 second on average to solve and give an isomorphism for.
  
## Experiments Conducted

The formula has $O(n^4)$ clauses, so its size is the limiting factor: `biginstance.txt` ($n = 100$) produces about 16.3 million clauses  and takes about 12 s on average to solve.
Instances up to about 100 vertices therefore run in reasonable time.One can generate satisfiable instances to test the code using the instance_generator.py . Simply call the GraphGenerator.generateTestInstance function with the vertex count and output file path as arguments to generate a satisfiable instance .
