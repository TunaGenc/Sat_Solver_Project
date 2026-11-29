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
4. No two vertices of $G_1$ are mapped to the same vertex:
$\neg x_{v,u} \lor \neg x_{w,u}$ for every $u \in V_2$ and $v \neq w$.
5. Every vertex of $G_2$ has some vertex mapped to it:
$\bigvee_{v \in V_1} x_{v,u}$ for every $u \in V_2$.
6. Loops are preserved:
$\neg x_{v,u}$ for every $v, u$ such that exactly one of $(v, v) \in E_1$ and $(u, u) \in E_2$ holds.
7. Edges between distinct vertices are preserved:
$\neg x_{v,u} \lor \neg x_{w,z}$ for every $v \neq w$ and $u \neq z$ such that exactly one of $(v, w) \in E_1$ and $(u, z) \in E_2$ holds.



