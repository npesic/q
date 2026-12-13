# The Bell State: Math and Notation

Notes on the mathematics behind the Bell state $|\Phi^+\rangle$ that is built by
`use-a-qc-today/bell-state.py`. They follow IBM's lesson
[Quantum mechanics basics](https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/quantum-mechanics-basics)
and add worked examples.

```python
bell = QuantumCircuit(2)
bell.h(0)        # Hadamard on qubit 0  -> superposition
bell.cx(0, 1)    # CNOT, control 0, target 1 -> entanglement
bell.measure_all()
```

Result:

$$
|\Phi^+\rangle = \frac{1}{\sqrt{2}}\left(|00\rangle + |11\rangle\right)
$$

---

## Contents

1. [Dirac notation](#1-dirac-notation)
2. [The Hilbert space](#2-the-hilbert-space)
3. [Dirac notation and linear algebra](#3-dirac-notation-and-linear-algebra)
4. [$|\Phi^+\rangle$ as vectors and matrices](#4-phi-plus-as-vectors-and-matrices)
5. [The Hadamard gate](#5-the-hadamard-gate)
6. [The Pauli matrices](#6-the-pauli-matrices)
7. [The CNOT gate](#7-the-cnot-gate)
8. [The Bell circuit step by step](#8-the-bell-circuit-step-by-step)
9. [More examples](#9-more-examples)
10. [Check it yourself with Python](#10-check-it-yourself-with-python)
11. [Cheat sheet](#11-cheat-sheet)

---

## 1. Dirac notation

Paul Dirac introduced **bra-ket notation**, a short way to write vectors in
quantum mechanics.

| Symbol | Name | Meaning |
|---|---|---|
| $\lvert\psi\rangle$ | ket | a column vector (a quantum state) |
| $\langle\psi\rvert$ | bra | a row vector, the conjugate transpose of $\lvert\psi\rangle$ |
| $\langle\phi\vert\psi\rangle$ | bra-ket | inner product, a complex number |
| $\lvert\phi\rangle\langle\psi\rvert$ | ket-bra | outer product, a matrix (operator) |
| $\lvert a\rangle\otimes\lvert b\rangle = \lvert a\rangle\lvert b\rangle = \lvert ab\rangle$ | tensor product | joint state of two systems |
| $\langle\psi\rvert A\lvert\psi\rangle$ | expectation value | average result of measuring observable $A$ |

The text inside the ket is only a **label**. $|0\rangle$ is not the zero
vector. It is the qubit state named "0". The zero vector is written $0$, with no
brackets.

The two states of one qubit in the **computational basis** (the Z basis) are

$$
|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad
|1\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}.
$$

Any one-qubit state is a combination (a **superposition**) of them:

$$
|\psi\rangle = \alpha|0\rangle + \beta|1\rangle = \begin{pmatrix} \alpha \\ \beta \end{pmatrix},
\qquad \alpha,\beta\in\mathbb{C}, \qquad |\alpha|^2+|\beta|^2 = 1.
$$

$\alpha$ and $\beta$ are **amplitudes**. When you measure, you get 0 with
probability $|\alpha|^2$ and 1 with probability $|\beta|^2$. This is the
**Born rule**.

### Why use it?

Dirac notation does not depend on a basis, and it stays short when vectors get
big. For 10 qubits the state vector has $2^{10} = 1024$ entries, but
$\frac{1}{\sqrt 2}(|0000000000\rangle + |1111111111\rangle)$ fits on one line.

---

## 2. The Hilbert space

A **Hilbert space** $\mathcal{H}$ is a vector space with an **inner product**
$\langle\phi|\psi\rangle$ that is also *complete*: every Cauchy sequence of
vectors converges inside the space. Every finite-dimensional complex inner-product
space is complete, so for qubits a Hilbert space is simply $\mathbb{C}^n$ with the
inner product

$$
\langle\phi|\psi\rangle = \sum_{k} \phi_k^{*}\,\psi_k .
$$

The inner product satisfies these rules:

| Property | Formula |
|---|---|
| Conjugate symmetry | $\langle\phi\vert\psi\rangle = \langle\psi\vert\phi\rangle^{*}$ |
| Linear in the second argument | $\langle\phi\vert(a\psi_1 + b\psi_2)\rangle = a\langle\phi\vert\psi_1\rangle + b\langle\phi\vert\psi_2\rangle$ |
| Positive definite | $\langle\psi\vert\psi\rangle \ge 0$, and $= 0$ only for $\psi = 0$ |

From this you get:

* **Norm (length):** $\lVert\psi\rVert = \sqrt{\langle\psi|\psi\rangle}$. A physical
  state has $\lVert\psi\rVert = 1$ (it is *normalized*).
* **Orthogonality:** $\langle\phi|\psi\rangle = 0$. Orthogonal states can be told
  apart perfectly by a measurement.
* **Orthonormal basis:** $\langle i|j\rangle = \delta_{ij}$, for example
  $\langle 0|0\rangle = 1$, $\langle 0|1\rangle = 0$.
* **Completeness relation:** $\sum_i |i\rangle\langle i| = I$. For one qubit,
  $|0\rangle\langle 0| + |1\rangle\langle 1| = I$.

### Dimension grows exponentially

| System | Hilbert space | Dimension | Basis |
|---|---|---|---|
| 1 qubit | $\mathbb{C}^2$ | 2 | $\lvert 0\rangle, \lvert 1\rangle$ |
| 2 qubits | $\mathbb{C}^2\otimes\mathbb{C}^2 = \mathbb{C}^4$ | 4 | $\lvert 00\rangle, \lvert 01\rangle, \lvert 10\rangle, \lvert 11\rangle$ |
| 3 qubits | $\mathbb{C}^8$ | 8 | $\lvert 000\rangle,\dots,\lvert 111\rangle$ |
| $n$ qubits | $(\mathbb{C}^2)^{\otimes n} = \mathbb{C}^{2^n}$ | $2^n$ | all $n$-bit strings |

The Hilbert space of several qubits is the **tensor product** of the one-qubit
spaces. That is why $n$ qubits need $2^n$ complex numbers to describe, and why
classical computers struggle to simulate many qubits.

### Example: inner products

Let $|+\rangle = \frac{1}{\sqrt2}(|0\rangle + |1\rangle)$ and
$|-\rangle = \frac{1}{\sqrt2}(|0\rangle - |1\rangle)$.

$$
\langle +|-\rangle = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 1 \end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix} 1 \\ -1 \end{pmatrix}
= \frac{1}{2}(1 - 1) = 0
$$

So $|+\rangle$ and $|-\rangle$ are orthogonal: together they form another
orthonormal basis, the **X basis**.

$$
\langle 0|+\rangle = \begin{pmatrix} 1 & 0 \end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{1}{\sqrt2},
\qquad |\langle 0|+\rangle|^2 = \frac12 .
$$

The squared inner product $|\langle\phi|\psi\rangle|^2$ is the probability that
state $|\psi\rangle$ is measured as $|\phi\rangle$. Measuring $|+\rangle$ in the
Z basis gives 0 half the time.

---

## 3. Dirac notation and linear algebra

Each piece of Dirac notation is a standard linear-algebra operation.

| Dirac | Linear algebra | Example |
|---|---|---|
| ket $\lvert\psi\rangle$ | column vector $\mathbf{v}$ | $\lvert 1\rangle = (0, 1)^T$ |
| bra $\langle\psi\rvert$ | conjugate transpose $\mathbf{v}^\dagger = (\mathbf{v}^*)^T$ | $\langle i\rvert = \frac{1}{\sqrt2}(1, -i)$ |
| $\langle\phi\vert\psi\rangle$ | dot product $\mathbf{u}^\dagger\mathbf{v}$ | $\langle 0\vert 1\rangle = 0$ |
| $\lvert\phi\rangle\langle\psi\rvert$ | outer product $\mathbf{u}\mathbf{v}^\dagger$ (a matrix) | $\lvert 0\rangle\langle 1\rvert = \begin{pmatrix}0&1\\0&0\end{pmatrix}$ |
| $U\lvert\psi\rangle$ | matrix times vector | $X\lvert 0\rangle = \lvert 1\rangle$ |
| $\langle\phi\rvert U\lvert\psi\rangle$ | matrix element $\mathbf{u}^\dagger U \mathbf{v}$ | $\langle 1\rvert X\lvert 0\rangle = 1$ |
| $\lvert a\rangle\otimes\lvert b\rangle$ | Kronecker product | $\lvert 0\rangle\otimes\lvert 1\rangle = (0,1,0,0)^T$ |
| $U^\dagger$ | conjugate transpose of a matrix | $Y^\dagger = Y$ |
| unitary: $U^\dagger U = I$ | columns are orthonormal | every quantum gate |
| Hermitian: $A^\dagger = A$ | real eigenvalues | every observable |

### Going from linear algebra to Dirac notation

Every matrix can be written as a sum of ket-bras:

$$
M = \sum_{i,j} M_{ij}\,|i\rangle\langle j| .
$$

Example: the X (NOT) gate.

$$
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}
= 0\,|0\rangle\langle0| + 1\,|0\rangle\langle1| + 1\,|1\rangle\langle0| + 0\,|1\rangle\langle1|
= |0\rangle\langle1| + |1\rangle\langle0| .
$$

Read it from right to left: "take $|1\rangle$ to $|0\rangle$, take $|0\rangle$ to
$|1\rangle$". Applying it:

$$
X|0\rangle = |0\rangle\underbrace{\langle1|0\rangle}_{0} + |1\rangle\underbrace{\langle0|0\rangle}_{1} = |1\rangle .
$$

### The Kronecker (tensor) product

For vectors:

$$
\begin{pmatrix} a_0 \\ a_1 \end{pmatrix} \otimes \begin{pmatrix} b_0 \\ b_1 \end{pmatrix}
= \begin{pmatrix} a_0 \begin{pmatrix} b_0 \\ b_1 \end{pmatrix} \\ a_1 \begin{pmatrix} b_0 \\ b_1 \end{pmatrix} \end{pmatrix}
= \begin{pmatrix} a_0 b_0 \\ a_0 b_1 \\ a_1 b_0 \\ a_1 b_1 \end{pmatrix}.
$$

For matrices, each entry of $A$ multiplies a whole copy of $B$:

$$
A\otimes B = \begin{pmatrix} a_{00} B & a_{01} B \\ a_{10} B & a_{11} B \end{pmatrix}.
$$

Useful rule: $(A\otimes B)(|a\rangle\otimes|b\rangle) = A|a\rangle \otimes B|b\rangle$.
A gate on one qubit acts as $U\otimes I$ (or $I\otimes U$) on the two-qubit space.

---

## 4. Phi-plus as vectors and matrices

### Step 1: the two-qubit basis vectors

$$
|00\rangle = |0\rangle\otimes|0\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}\otimes\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix},
\qquad
|01\rangle = \begin{pmatrix} 0 \\ 1 \\ 0 \\ 0 \end{pmatrix},
\qquad
|10\rangle = \begin{pmatrix} 0 \\ 0 \\ 1 \\ 0 \end{pmatrix},
\qquad
|11\rangle = \begin{pmatrix} 1\cdot 0 \\ 0 \cdot 1 \\ 1\cdot 0 \\ 1\cdot 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \\ 1 \end{pmatrix}.
$$

Rule of thumb: read the bit string as a binary number. $|11\rangle$ is "3", so it
has a 1 in position 3 (counting from 0).

### Step 2: add and normalize

$$
|\Phi^+\rangle = \frac{1}{\sqrt{2}}\left(|00\rangle + |11\rangle\right)
= \frac{1}{\sqrt{2}}\left[\begin{pmatrix} 1 \\ 0 \\ 0 \\ 0 \end{pmatrix} + \begin{pmatrix} 0 \\ 0 \\ 0 \\ 1 \end{pmatrix}\right]
= \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}
\approx \begin{pmatrix} 0.7071 \\ 0 \\ 0 \\ 0.7071 \end{pmatrix}.
$$

### Step 3: check the normalization

$$
\langle\Phi^+|\Phi^+\rangle = \frac{1}{2}\begin{pmatrix} 1 & 0 & 0 & 1 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}
= \frac{1}{2}(1 + 1) = 1 .
$$

Without the factor $\frac{1}{\sqrt2}$ the length would be $\sqrt 2$. That factor
is the **normalization constant**.

### Step 4: measurement probabilities

| Outcome | Amplitude | Probability |
|---|---|---|
| 00 | $\frac{1}{\sqrt2}$ | $\frac12$ |
| 01 | $0$ | $0$ |
| 10 | $0$ | $0$ |
| 11 | $\frac{1}{\sqrt2}$ | $\frac12$ |

This is what `use-a-qc-today/sym.png` shows: about 500 counts of `00` and about
500 counts of `11` in 1000 shots. On the real QPU (`qpu-run.png`) a few `01` and
`10` also appear because of hardware noise.

### Step 5: the state as a matrix (density matrix)

A state can also be written as the matrix $\rho = |\psi\rangle\langle\psi|$,
called the **density matrix**. It is the outer product of the column vector with
its conjugate transpose:

$$
\rho_{\Phi^+} = |\Phi^+\rangle\langle\Phi^+|
= \frac{1}{2}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}\begin{pmatrix} 1 & 0 & 0 & 1 \end{pmatrix}
= \frac{1}{2}\begin{pmatrix} 1 & 0 & 0 & 1 \\ 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 0 \\ 1 & 0 & 0 & 1 \end{pmatrix}.
$$

In Dirac notation:

$$
\rho_{\Phi^+} = \tfrac12\left(|00\rangle\langle00| + |00\rangle\langle11| + |11\rangle\langle00| + |11\rangle\langle11|\right).
$$

* The **diagonal** $(\frac12, 0, 0, \frac12)$ holds the measurement
  probabilities.
* The **off-diagonal** corners ($\frac12$) are the *coherences*. They separate a
  real superposition from a coin that is 00 or 11 with equal chance. Hardware
  noise (decoherence) shrinks them toward 0.
* $\operatorname{Tr}(\rho) = 1$, and $\rho^2 = \rho$ because the state is pure.

### Step 6: why $|\Phi^+\rangle$ is entangled

Suppose $|\Phi^+\rangle$ could be split into two separate one-qubit states:

$$
(a|0\rangle + b|1\rangle)\otimes(c|0\rangle + d|1\rangle)
= \begin{pmatrix} ac \\ ad \\ bc \\ bd \end{pmatrix}
\overset{?}{=} \frac{1}{\sqrt2}\begin{pmatrix} 1 \\ 0 \\ 0 \\ 1 \end{pmatrix}.
$$

Then $ac \ne 0$ and $bd \ne 0$, so $a, b, c, d$ are all nonzero. But $ad = 0$ needs
$a = 0$ or $d = 0$. That is a contradiction. No product state works, so the two
qubits are **entangled**: neither has a state of its own.

A shorter test: write the four amplitudes as a $2\times2$ matrix
$\begin{pmatrix}\psi_{00} & \psi_{01}\\ \psi_{10} & \psi_{11}\end{pmatrix}$.
The state is a product state exactly when the determinant is 0. For
$|\Phi^+\rangle$ the determinant is $\frac{1}{\sqrt2}\cdot\frac{1}{\sqrt2} - 0 = \frac12 \neq 0$,
so it is entangled.

### Step 7: what one qubit sees (partial trace)

Tracing out qubit B gives the state of qubit A alone:

$$
\rho_A = \operatorname{Tr}_B(\rho_{\Phi^+}) = \frac12\left(|0\rangle\langle0| + |1\rangle\langle1|\right)
= \frac12\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = \frac{I}{2}.
$$

This is the **maximally mixed** state: each qubit alone is a fair coin with no
coherence. All the information is in the correlation between the two qubits.

---

## 5. The Hadamard gate

### Definition

$$
H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
= \frac{1}{\sqrt2}\left(|0\rangle\langle0| + |0\rangle\langle1| + |1\rangle\langle0| - |1\rangle\langle1|\right).
$$

### Action on the basis states

$$
H|0\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{1}{\sqrt2}(|0\rangle + |1\rangle) = |+\rangle
$$

$$
H|1\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} 0 \\ 1 \end{pmatrix}
= \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \frac{1}{\sqrt2}(|0\rangle - |1\rangle) = |-\rangle
$$

A compact formula for both: $H|x\rangle = \frac{1}{\sqrt2}\sum_{y\in\{0,1\}}(-1)^{xy}|y\rangle$.

### $H$ as a function

Because $H$ is linear, it is a function $\mathbb{C}^2 \to \mathbb{C}^2$ on the
amplitudes:

$$
H:\ \begin{pmatrix} \alpha \\ \beta \end{pmatrix} \longmapsto \begin{pmatrix} \frac{\alpha+\beta}{\sqrt2} \\[4pt] \frac{\alpha-\beta}{\sqrt2} \end{pmatrix}.
$$

It maps sums and differences: the new "0" amplitude is the sum, the new "1"
amplitude is the difference.

### Applying $H$ to itself: $H\circ H = I$

**As function composition.** Feed the output back in:

$$
H\big(H(\alpha,\beta)\big)
= H\!\left(\tfrac{\alpha+\beta}{\sqrt2},\ \tfrac{\alpha-\beta}{\sqrt2}\right)
= \left(\frac{\frac{\alpha+\beta}{\sqrt2} + \frac{\alpha-\beta}{\sqrt2}}{\sqrt2},\ \frac{\frac{\alpha+\beta}{\sqrt2} - \frac{\alpha-\beta}{\sqrt2}}{\sqrt2}\right)
= \left(\frac{2\alpha}{2},\ \frac{2\beta}{2}\right) = (\alpha, \beta).
$$

**As a matrix product.**

$$
H\cdot H = \frac{1}{2}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}\begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}
= \frac{1}{2}\begin{pmatrix} 1\cdot1 + 1\cdot1 & 1\cdot1 + 1\cdot(-1) \\ 1\cdot1 + (-1)\cdot1 & 1\cdot1 + (-1)(-1) \end{pmatrix}
= \frac{1}{2}\begin{pmatrix} 2 & 0 \\ 0 & 2 \end{pmatrix} = I .
$$

So $H^2 = I$, $H^{-1} = H$, and in general $H^n = I$ for even $n$ and $H^n = H$
for odd $n$. Since $H$ is also real and symmetric, $H^\dagger = H$, so
$H^\dagger H = I$: $H$ is **unitary** and **Hermitian**.

**As interference.** Follow $|0\rangle$ through two Hadamards in Dirac notation:

$$
HH|0\rangle = H\,\frac{1}{\sqrt2}(|0\rangle + |1\rangle)
= \frac{1}{\sqrt2}\left(H|0\rangle + H|1\rangle\right)
= \frac{1}{2}\left(|0\rangle + |1\rangle + |0\rangle - |1\rangle\right)
= \frac{1}{2}\big(2|0\rangle + \underbrace{(1-1)}_{0}|1\rangle\big) = |0\rangle .
$$

The two paths to $|1\rangle$ have opposite signs and cancel (**destructive
interference**). The two paths to $|0\rangle$ add up (**constructive
interference**). A fair coin flipped twice stays random. A qubit sent through two
Hadamards does not: it returns to $|0\rangle$ every time.

### $H$ with calculus: the matrix exponential

Gates are often written as $U = e^{-i\theta A/2}$ for a Hermitian matrix $A$.
The exponential of a matrix is defined by the same Taylor series as for numbers:

$$
e^{M} = \sum_{k=0}^{\infty}\frac{M^k}{k!} = I + M + \frac{M^2}{2!} + \frac{M^3}{3!} + \cdots
$$

Let $\hat n = \frac{X + Z}{\sqrt2}$. Then $H = \hat n$, and $\hat n^2 = I$
(shown above). For any matrix $A$ with $A^2 = I$, the even powers give $I$ and the
odd powers give $A$, so the series splits into the series for cosine and sine:

$$
e^{i\theta A} = \Big(1 - \tfrac{\theta^2}{2!} + \tfrac{\theta^4}{4!} - \cdots\Big) I + i\Big(\theta - \tfrac{\theta^3}{3!} + \cdots\Big) A
= \cos\theta\, I + i\sin\theta\, A .
$$

At $\theta = \pi/2$ this gives $e^{i\frac{\pi}{2}H} = iH$, so

$$
H = -i\,e^{i\frac{\pi}{2}H} = -i\,e^{i\frac{\pi}{2}\cdot\frac{X+Z}{\sqrt2}} .
$$

Up to the global phase $-i$, the Hadamard is a rotation by $\pi$ (180°) on the
Bloch sphere about the axis halfway between X and Z. Rotating by 180° twice is a
full 360° turn, which is another way to see $H^2 = I$.

Taking the derivative also shows that $A$ **generates** the rotation:

$$
\frac{d}{d\theta}e^{i\theta A}\Big|_{\theta=0} = iA .
$$

### Hadamard on two qubits

$$
H\otimes H = \frac{1}{2}\begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & -1 & 1 & -1 \\ 1 & 1 & -1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix},
\qquad
(H\otimes H)|00\rangle = \frac{1}{2}\left(|00\rangle + |01\rangle + |10\rangle + |11\rangle\right).
$$

This is an equal superposition of all four bit strings, but it is **not**
entangled: it equals $|+\rangle\otimes|+\rangle$. You need a two-qubit gate such
as CNOT to create entanglement.

---

## 6. The Pauli matrices

$$
I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad
X = \sigma_x = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad
Y = \sigma_y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \quad
Z = \sigma_z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.
$$

### As gates

| Gate | On $\lvert 0\rangle$ | On $\lvert 1\rangle$ | Effect |
|---|---|---|---|
| $X$ | $\lvert 1\rangle$ | $\lvert 0\rangle$ | bit flip (quantum NOT) |
| $Y$ | $i\lvert 1\rangle$ | $-i\lvert 0\rangle$ | bit flip and phase flip |
| $Z$ | $\lvert 0\rangle$ | $-\lvert 1\rangle$ | phase flip |

Worked example: $Y|0\rangle = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 0 \\ i \end{pmatrix} = i|1\rangle$.

Worked example on a superposition:
$Z|+\rangle = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{1}{\sqrt2}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = |-\rangle$.
The Z basis probabilities do not change (still 50/50), but the state is different.
Applying $H$ afterwards shows it: $H|+\rangle = |0\rangle$ while $H|-\rangle = |1\rangle$.

### Algebraic properties

* Each squares to the identity: $X^2 = Y^2 = Z^2 = I$.
* Each is Hermitian ($\sigma^\dagger = \sigma$) and unitary, with trace 0 and
  eigenvalues $+1$ and $-1$.
* Products: $XY = iZ$, $YZ = iX$, $ZX = iY$, and $XYZ = iI$.
* They anticommute: $XY = -YX$, and so on.
* Commutator: $[\sigma_j, \sigma_k] = 2i\,\epsilon_{jkl}\,\sigma_l$, for example
  $[X, Y] = XY - YX = 2iZ$.
* Hadamard swaps X and Z: $HXH = Z$, $HZH = X$, $HYH = -Y$. This is why "apply H,
  then measure in Z" is the same as measuring in X.
* $H = \frac{1}{\sqrt2}(X + Z)$.
* $\{I, X, Y, Z\}$ is a basis for all $2\times2$ matrices. Any Hermitian
  $2\times 2$ matrix is $a_0 I + a_x X + a_y Y + a_z Z$ with real $a$'s.

Check $XY = iZ$:

$$
XY = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}
= \begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} = i\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} = iZ .
$$

### Eigenvectors: the three measurement bases

| Observable | Eigenvalue $+1$ | Eigenvalue $-1$ | Basis |
|---|---|---|---|
| $Z$ | $\lvert 0\rangle$ | $\lvert 1\rangle$ | Z (computational) |
| $X$ | $\lvert +\rangle = \frac{1}{\sqrt2}(\lvert 0\rangle + \lvert 1\rangle)$ | $\lvert -\rangle = \frac{1}{\sqrt2}(\lvert 0\rangle - \lvert 1\rangle)$ | X |
| $Y$ | $\lvert i\rangle = \frac{1}{\sqrt2}(\lvert 0\rangle + i\lvert 1\rangle)$ | $\lvert -i\rangle = \frac{1}{\sqrt2}(\lvert 0\rangle - i\lvert 1\rangle)$ | Y |

Check one: $X|-\rangle = \frac{1}{\sqrt2}\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}\begin{pmatrix} 1 \\ -1 \end{pmatrix} = \frac{1}{\sqrt2}\begin{pmatrix} -1 \\ 1 \end{pmatrix} = -|-\rangle$.

### As observables: expectation values

When you measure observable $A$ many times, the average result is
$\langle A\rangle = \langle\psi|A|\psi\rangle$. With outcome 0 counted as $+1$ and
outcome 1 as $-1$:

| State | $\langle Z\rangle$ | $\langle X\rangle$ | $\langle Y\rangle$ |
|---|---|---|---|
| $\lvert 0\rangle$ | $+1$ | $0$ | $0$ |
| $\lvert 1\rangle$ | $-1$ | $0$ | $0$ |
| $\lvert +\rangle$ | $0$ | $+1$ | $0$ |
| $\lvert i\rangle$ | $0$ | $0$ | $+1$ |

Example: $\langle +|Z|+\rangle = \frac12\begin{pmatrix}1 & 1\end{pmatrix}\begin{pmatrix}1 \\ -1\end{pmatrix} = 0$,
which is $P(0) - P(1) = \frac12 - \frac12$.

### Two-qubit Pauli observables on $|\Phi^+\rangle$

$Z\otimes Z$ measures whether the two bits agree ($+1$) or disagree ($-1$):

$$
Z\otimes Z = \operatorname{diag}(1, -1, -1, 1),
\qquad
\langle\Phi^+|Z\otimes Z|\Phi^+\rangle = \tfrac12(1 + 1) = +1 .
$$

| Observable | $\lvert\Phi^+\rangle$ | $\lvert\Phi^-\rangle$ | $\lvert\Psi^+\rangle$ | $\lvert\Psi^-\rangle$ |
|---|---|---|---|---|
| $\langle Z\otimes Z\rangle$ | $+1$ | $+1$ | $-1$ | $-1$ |
| $\langle X\otimes X\rangle$ | $+1$ | $-1$ | $+1$ | $-1$ |
| $\langle Y\otimes Y\rangle$ | $-1$ | $+1$ | $+1$ | $-1$ |

Each Bell state gives a perfect correlation ($\pm 1$) in **every** Pauli basis,
while each single qubit is completely random ($\langle Z\otimes I\rangle = 0$).
No product state does this. It is the basis of the CHSH test of Bell's theorem.
The signs in each column also identify the Bell state, which is how a Bell
measurement works.

---

## 7. The CNOT gate

CNOT (controlled-NOT, `cx` in Qiskit) flips the **target** qubit when the
**control** qubit is $|1\rangle$:

$$
\text{CNOT}\,|c, t\rangle = |c,\ t \oplus c\rangle,
$$

where $\oplus$ is addition mod 2 (XOR).

| Input $\lvert c\,t\rangle$ | Output |
|---|---|
| $\lvert 00\rangle$ | $\lvert 00\rangle$ |
| $\lvert 01\rangle$ | $\lvert 01\rangle$ |
| $\lvert 10\rangle$ | $\lvert 11\rangle$ |
| $\lvert 11\rangle$ | $\lvert 10\rangle$ |

### Matrix (textbook order: control is the left qubit)

Each column of a gate matrix is the image of a basis vector. Column $k$ is
$\text{CNOT}$ applied to basis state $k$:

$$
\text{CNOT} =
\begin{pmatrix}
1 & 0 & 0 & 0 \\
0 & 1 & 0 & 0 \\
0 & 0 & 0 & 1 \\
0 & 0 & 1 & 0
\end{pmatrix}
= \begin{pmatrix} I & 0 \\ 0 & X \end{pmatrix}.
$$

The block form says it plainly: if the control is 0, do $I$ to the target; if
the control is 1, do $X$.

### Projector form

$$
\text{CNOT} = |0\rangle\langle0|\otimes I + |1\rangle\langle1|\otimes X .
$$

Check it with Kronecker products:

$$
|0\rangle\langle0|\otimes I = \begin{pmatrix}1&0\\0&0\end{pmatrix}\otimes I = \begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
\qquad
|1\rangle\langle1|\otimes X = \begin{pmatrix}0&0\\0&1\end{pmatrix}\otimes X = \begin{pmatrix}0&0&0&0\\0&0&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}.
$$

Their sum is the CNOT matrix above.

### Properties

* $\text{CNOT}^2 = I$: applying it twice undoes it.
* It is unitary and Hermitian (a real symmetric permutation matrix).
* It is **not** a tensor product $A\otimes B$ of one-qubit gates. That is what
  lets it create entanglement.
* With Hadamards around it, control and target swap:
  $(H\otimes H)\,\text{CNOT}_{A\to B}\,(H\otimes H) = \text{CNOT}_{B\to A}$.

### Example: CNOT on a superposition

$$
\text{CNOT}\,\big(|+\rangle\otimes|0\rangle\big)
= \text{CNOT}\,\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\\0\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}\begin{pmatrix}1\\0\\1\\0\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}1\\0\\0\\1\end{pmatrix} = |\Phi^+\rangle .
$$

A product state goes in, an entangled state comes out.

### Example: CNOT does nothing to $|{+}{+}\rangle$

$$
\text{CNOT}\,\big(|+\rangle\otimes|+\rangle\big) = \text{CNOT}\,\tfrac12(1,1,1,1)^T = \tfrac12(1,1,1,1)^T = |+\rangle\otimes|+\rangle .
$$

The target $|+\rangle$ is an eigenstate of $X$ ($X|+\rangle = |+\rangle$), so
flipping it changes nothing. CNOT does not always entangle: the result depends
on the input.

---

## 8. The Bell circuit step by step

### Qubit order: textbook vs. Qiskit

> **Watch out.** Textbooks write the first qubit on the **left**:
> $|q_0 q_1\rangle$. Qiskit is **little-endian**: qubit 0 is the **rightmost**
> bit, $|q_1 q_0\rangle$. The physics is the same but the matrices look
> different. In Qiskit, $|01\rangle$ means qubit 0 is 1 and qubit 1 is 0.

The vector for $|\Phi^+\rangle$ is $\frac{1}{\sqrt2}(1,0,0,1)^T$ in both
conventions because $00$ and $11$ read the same backwards. Intermediate states
and gate matrices differ.

### Textbook order ($|q_0 q_1\rangle$, $q_0$ on the left)

**Start:** $|00\rangle = (1, 0, 0, 0)^T$.

**Step 1: Hadamard on $q_0$**, the matrix $H\otimes I$:

$$
H\otimes I = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & -1 & 0 \\ 0 & 1 & 0 & -1 \end{pmatrix},
\qquad
(H\otimes I)|00\rangle = \frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\\0\end{pmatrix} = \frac{1}{\sqrt2}(|00\rangle + |10\rangle) = |+\rangle|0\rangle .
$$

**Step 2: CNOT, control $q_0$, target $q_1$:**

$$
\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\1\\0\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}1\\0\\0\\1\end{pmatrix} = |\Phi^+\rangle .
$$

**The whole circuit as one matrix:**

$$
U_{\text{Bell}} = \text{CNOT}\,(H\otimes I) = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 0 & 1 & 0 & -1 \\ 1 & 0 & -1 & 0 \end{pmatrix}.
$$

Gates are applied right to left: the first gate is the rightmost factor.

### Qiskit order ($|q_1 q_0\rangle$, $q_0$ on the right)

This is the version in the IBM lesson and the matrices that
`qiskit.quantum_info.Operator` returns.

**Step 1: Hadamard on $q_0$** is now $I\otimes H$:

$$
H_0 = I\otimes H = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 & 1 & 0 & 0 \\ 1 & -1 & 0 & 0 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & -1 \end{pmatrix},
\qquad
H_0|00\rangle = \frac{1}{\sqrt2}\begin{pmatrix}1\\1\\0\\0\end{pmatrix} = \frac{1}{\sqrt2}(|00\rangle + |01\rangle).
$$

**Step 2: `cx(0, 1)`**, with control $q_0$ (right bit) and target $q_1$ (left bit):

$$
\text{CNOT}_{0\to1} = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \end{pmatrix},
\qquad
\text{CNOT}_{0\to1}\,\frac{1}{\sqrt2}\begin{pmatrix}1\\1\\0\\0\end{pmatrix} = \frac{1}{\sqrt2}\begin{pmatrix}1\\0\\0\\1\end{pmatrix}.
$$

It swaps $|01\rangle \leftrightarrow |11\rangle$: whenever the right bit is 1, flip
the left bit.

**Step 3: measure.** `00` with probability $|1/\sqrt2|^2 = 0.5$, `11` with
probability $0.5$.

---

## 9. More examples

### 9.1 All four Bell states

$$
\begin{aligned}
|\Phi^+\rangle &= \tfrac{1}{\sqrt2}(|00\rangle + |11\rangle) = \tfrac{1}{\sqrt2}(1, 0, 0, 1)^T \\
|\Phi^-\rangle &= \tfrac{1}{\sqrt2}(|00\rangle - |11\rangle) = \tfrac{1}{\sqrt2}(1, 0, 0, -1)^T \\
|\Psi^+\rangle &= \tfrac{1}{\sqrt2}(|01\rangle + |10\rangle) = \tfrac{1}{\sqrt2}(0, 1, 1, 0)^T \\
|\Psi^-\rangle &= \tfrac{1}{\sqrt2}(|01\rangle - |10\rangle) = \tfrac{1}{\sqrt2}(0, 1, -1, 0)^T
\end{aligned}
$$

They are orthonormal (check any pair, for example
$\langle\Phi^+|\Phi^-\rangle = \frac12(1 - 1) = 0$), so they form the **Bell
basis** of $\mathbb{C}^4$.

* $\Phi$ states: the bits are always **equal** (00 or 11).
* $\Psi$ states: the bits are always **different** (01 or 10).
* $+$ or $-$: the relative phase. It does not show in a Z measurement but does
  show in an X measurement (see the $\langle X\otimes X\rangle$ row in section 6).

The Bell circuit $U_{\text{Bell}}$ maps the computational basis onto the Bell
basis (textbook order). Its columns are the four Bell states:

$$
U_{\text{Bell}}|00\rangle = |\Phi^+\rangle,\quad
U_{\text{Bell}}|01\rangle = |\Psi^+\rangle,\quad
U_{\text{Bell}}|10\rangle = |\Phi^-\rangle,\quad
U_{\text{Bell}}|11\rangle = |\Psi^-\rangle .
$$

So you prepare any Bell state by flipping inputs with $X$ before the circuit.

### 9.2 The lesson's exercise: make $|\Psi^-\rangle$

The IBM lesson asks you to change the circuit to produce $|\Psi^-\rangle$ and to
verify it with matrix algebra. Hint: the X gate.

**Solution (textbook order).** Apply $X$ to both qubits first, then the Bell
circuit:

$$
(X\otimes X)|00\rangle = |11\rangle = (0,0,0,1)^T
$$

$$
(H\otimes I)|11\rangle = \frac{1}{\sqrt2}\begin{pmatrix} 1 & 0 & 1 & 0 \\ 0 & 1 & 0 & 1 \\ 1 & 0 & -1 & 0 \\ 0 & 1 & 0 & -1 \end{pmatrix}\begin{pmatrix}0\\0\\0\\1\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}0\\1\\0\\-1\end{pmatrix} = |-\rangle|1\rangle
$$

$$
\text{CNOT}\,\frac{1}{\sqrt2}\begin{pmatrix}0\\1\\0\\-1\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&0&1\\0&0&1&0\end{pmatrix}\begin{pmatrix}0\\1\\0\\-1\end{pmatrix}
= \frac{1}{\sqrt2}\begin{pmatrix}0\\1\\-1\\0\end{pmatrix} = |\Psi^-\rangle . \checkmark
$$

**In Qiskit:**

```python
qc = QuantumCircuit(2)
qc.x(0)
qc.x(1)
qc.h(0)
qc.cx(0, 1)
```

Qiskit returns the vector $\frac{1}{\sqrt2}(0, -1, 1, 0)^T$, which in its
little-endian labels is $\frac{1}{\sqrt2}(|10\rangle - |01\rangle) = -|\Psi^-\rangle$.
The extra $-1$ is a **global phase**. It multiplies the whole state, so it has no
physical effect and no measurement can detect it. If you want the textbook signs
exactly in Qiskit's labels, start from $|\Phi^+\rangle$ and apply `qc.x(1)` then
`qc.z(1)` after the CNOT.

Other ways to get each Bell state from $|\Phi^+\rangle$, with one-qubit gates on
a single qubit (textbook order):

| From $\lvert\Phi^+\rangle$ apply | Result |
|---|---|
| $I$ | $\lvert\Phi^+\rangle$ |
| $Z$ on either qubit | $\lvert\Phi^-\rangle$ |
| $X$ on either qubit | $\lvert\Psi^+\rangle$ |
| $Z X$ on the first qubit ($X$ first, then $Z$) | $\lvert\Psi^-\rangle$ |

For example, $(Z\otimes I)|\Phi^+\rangle = \frac{1}{\sqrt2}(Z|0\rangle|0\rangle + Z|1\rangle|1\rangle) = \frac{1}{\sqrt2}(|00\rangle - |11\rangle) = |\Phi^-\rangle$.

This is **superdense coding**: Alice holds one half of $|\Phi^+\rangle$, applies
one of $I, X, Z, ZX$ to her qubit, and sends it to Bob. Bob can tell the four
Bell states apart, so one qubit carries two classical bits.

### 9.3 Undo the circuit: Bell measurement

Because every gate is unitary, running the circuit backwards undoes it. Both
CNOT and $H$ are their own inverses, so
$U_{\text{Bell}}^{-1} = (H\otimes I)\,\text{CNOT}$:

$$
(H\otimes I)\,\text{CNOT}\,|\Phi^+\rangle
= (H\otimes I)\,\frac{1}{\sqrt2}(|00\rangle + |10\rangle)
= (H\otimes I)\,|+\rangle|0\rangle = |0\rangle|0\rangle = |00\rangle .
$$

The same reverse circuit maps $|\Psi^+\rangle\to|01\rangle$,
$|\Phi^-\rangle\to|10\rangle$, $|\Psi^-\rangle\to|11\rangle$. Measuring after it
tells you which Bell state you had. This is the **Bell measurement** used in
teleportation and superdense coding.

### 9.4 Measuring $|\Phi^+\rangle$ in the X basis

To measure in the X basis, apply $H$ to each qubit, then measure in Z:

$$
(H\otimes H)|\Phi^+\rangle
= \frac{1}{2}\begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & -1 & 1 & -1 \\ 1 & 1 & -1 & -1 \\ 1 & -1 & -1 & 1 \end{pmatrix}\frac{1}{\sqrt2}\begin{pmatrix}1\\0\\0\\1\end{pmatrix}
= \frac{1}{2\sqrt2}\begin{pmatrix}2\\0\\0\\2\end{pmatrix} = |\Phi^+\rangle .
$$

You still get only `00` and `11`. The qubits are correlated in the X basis as
well:

$$
|\Phi^+\rangle = \frac{1}{\sqrt2}(|00\rangle + |11\rangle) = \frac{1}{\sqrt2}(|{+}{+}\rangle + |{-}{-}\rangle).
$$

A classical "both 0 or both 1" coin would give all four outcomes equally in this
basis. Correlation in more than one basis is the signature of entanglement.

```python
qc = QuantumCircuit(2)
qc.h(0); qc.cx(0, 1)   # |Phi+>
qc.h([0, 1])           # rotate to the X basis
qc.measure_all()       # still only "00" and "11"
```

### 9.5 Measuring one qubit: collapse

Measure only $q_0$ of $|\Phi^+\rangle$ and get 0, which has probability
$\frac12$. Keep the terms that agree with the result and renormalize:

$$
\frac{1}{\sqrt2}(|00\rangle + |11\rangle) \ \xrightarrow{\ q_0 = 0\ }\ |00\rangle .
$$

Now $q_1$ is certainly 0, however far away it is. As a formula, with the
projector $P_0 = |0\rangle\langle0|\otimes I$:

$$
|\psi'\rangle = \frac{P_0|\Phi^+\rangle}{\lVert P_0|\Phi^+\rangle\rVert}
= \frac{\frac{1}{\sqrt2}|00\rangle}{\frac{1}{\sqrt2}} = |00\rangle,
\qquad
P(q_0 = 0) = \langle\Phi^+|P_0|\Phi^+\rangle = \frac12 .
$$

This does not let you send a message: before Bob compares notes with Alice, his
qubit alone is still a fair coin ($\rho_B = I/2$, section 4).

### 9.6 Superposition is not a mixture

Compare two one-qubit states that both give 50/50 in the Z basis:

* the superposition $|+\rangle = \frac{1}{\sqrt2}(|0\rangle + |1\rangle)$, with
  $\rho = \frac12\begin{pmatrix}1 & 1\\1 & 1\end{pmatrix}$;
* a classical coin, "$|0\rangle$ or $|1\rangle$ with probability $\frac12$ each",
  with $\rho = \frac12\begin{pmatrix}1 & 0\\0 & 1\end{pmatrix}$.

Apply $H$ and measure. The superposition gives `0` every time
($H|+\rangle = |0\rangle$, interference). The coin still gives 50/50,
because $H\frac{I}{2}H = \frac{I}{2}$. The off-diagonal entries are the
difference.

### 9.7 Extending to three qubits: the GHZ state

Add one more CNOT:

```python
qc = QuantumCircuit(3)
qc.h(0)
qc.cx(0, 1)
qc.cx(1, 2)
```

$$
|\text{GHZ}\rangle = \frac{1}{\sqrt2}\left(|000\rangle + |111\rangle\right) = \frac{1}{\sqrt2}(1,0,0,0,0,0,0,1)^T \in \mathbb{C}^8 .
$$

Measurements give only `000` or `111`. Each extra qubit doubles the vector length
but needs only one more CNOT.

### 9.8 A general one-qubit state and the Bloch sphere

Up to a global phase, any normalized one-qubit state can be written

$$
|\psi\rangle = \cos\frac{\theta}{2}|0\rangle + e^{i\varphi}\sin\frac{\theta}{2}|1\rangle,
\qquad 0\le\theta\le\pi,\ 0\le\varphi<2\pi .
$$

$(\theta, \varphi)$ are polar and azimuthal angles on the **Bloch sphere**:

| State | $\theta$ | $\varphi$ | Position on the sphere |
|---|---|---|---|
| $\lvert 0\rangle$ | $0$ | any | north pole |
| $\lvert 1\rangle$ | $\pi$ | any | south pole |
| $\lvert +\rangle$ | $\pi/2$ | $0$ | $+x$ |
| $\lvert -\rangle$ | $\pi/2$ | $\pi$ | $-x$ |
| $\lvert i\rangle$ | $\pi/2$ | $\pi/2$ | $+y$ |

The Pauli gates are 180° rotations about the x, y and z axes, and $H$ is a 180°
rotation about the axis halfway between x and z (section 5). The Bloch sphere
only describes a single qubit. A qubit of an entangled pair sits at the center of
the sphere ($\rho = I/2$), not on its surface.

---

## 10. Check it yourself with Python

Every matrix in this document can be checked with NumPy and Qiskit. Run it with
the project's virtual environment (`source qiskit/bin/activate`):

```python
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector, Operator

s = 1 / np.sqrt(2)
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])
H = s * np.array([[1, 1], [1, -1]])
CNOT = np.array([[1, 0, 0, 0],
                 [0, 1, 0, 0],
                 [0, 0, 0, 1],
                 [0, 0, 1, 0]])          # textbook order, control = left qubit

ket00 = np.array([1, 0, 0, 0])

# H applied to itself is the identity
print(np.allclose(H @ H, I))                       # True

# Pauli identities
print(np.allclose(X @ Y, 1j * Z))                  # True
print(np.allclose(H @ X @ H, Z))                   # True

# Bell state by hand (textbook order)
phi_plus = CNOT @ np.kron(H, I) @ ket00
print(phi_plus)                                    # [0.707 0 0 0.707]

# Density matrix
print(np.outer(phi_plus, phi_plus.conj()))

# Correlations
for name, P in [("ZZ", Z), ("XX", X), ("YY", Y)]:
    print(name, np.real(phi_plus.conj() @ np.kron(P, P) @ phi_plus))  # 1, 1, -1

# Same circuit in Qiskit (little-endian)
qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
print(Statevector(qc))                             # [0.707, 0, 0, 0.707]
print(Operator(qc).data.round(3))                  # full 4x4 circuit matrix

# Exercise: |Psi->
qc = QuantumCircuit(2)
qc.x([0, 1]); qc.h(0); qc.cx(0, 1)
print(Statevector(qc))                             # [0, -0.707, 0.707, 0]
```

`Statevector(qc).draw("latex")` shows the state in Dirac notation in a Jupyter
notebook.

---

## 11. Cheat sheet

| Concept | Dirac notation | Linear algebra |
|---|---|---|
| Qubit basis | $\lvert 0\rangle, \lvert 1\rangle$ | $(1,0)^T, (0,1)^T$ |
| General qubit | $\alpha\lvert 0\rangle + \beta\lvert 1\rangle$ | $(\alpha, \beta)^T$, $\lvert\alpha\rvert^2 + \lvert\beta\rvert^2 = 1$ |
| Two qubits | $\lvert ab\rangle = \lvert a\rangle\otimes\lvert b\rangle$ | Kronecker product, length 4 |
| Bell state | $\frac{1}{\sqrt2}(\lvert 00\rangle + \lvert 11\rangle)$ | $\frac{1}{\sqrt2}(1,0,0,1)^T$ |
| Probability | $\lvert\langle x\vert\psi\rangle\rvert^2$ | squared magnitude of entry $x$ |
| Gate | $U\lvert\psi\rangle$ | unitary matrix times vector |
| Hadamard | $\lvert 0\rangle\mapsto\lvert +\rangle$, $\lvert 1\rangle\mapsto\lvert -\rangle$ | $\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}$, $H^2 = I$ |
| Pauli X, Y, Z | bit flip, both, phase flip | $\begin{pmatrix}0&1\\1&0\end{pmatrix}, \begin{pmatrix}0&-i\\i&0\end{pmatrix}, \begin{pmatrix}1&0\\0&-1\end{pmatrix}$ |
| CNOT | $\lvert c,t\rangle\mapsto\lvert c, t\oplus c\rangle$ | $\begin{pmatrix}I & 0\\0 & X\end{pmatrix}$ (textbook order) |
| Observable average | $\langle\psi\rvert A\lvert\psi\rangle$ | $\mathbf{v}^\dagger A\mathbf{v}$ |
| Density matrix | $\lvert\psi\rangle\langle\psi\rvert$ | outer product $\mathbf{v}\mathbf{v}^\dagger$ |

---

## References

* IBM Quantum Learning, *Quantum mechanics basics*:
  https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/quantum-mechanics-basics
* IBM Quantum Learning, *Build and run your first quantum program*:
  https://quantum.cloud.ibm.com/learning/en/courses/use-a-qc-today/build-and-run-your-first-quantum-program
* M. A. Nielsen and I. L. Chuang, *Quantum Computation and Quantum Information*,
  Cambridge University Press, chapters 1 and 2.
* Qiskit documentation, bit ordering:
  https://quantum.cloud.ibm.com/docs/en/qiskit/bit-ordering
